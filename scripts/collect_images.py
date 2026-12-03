#!/usr/bin/env python3
"""Capture original rendered PNGs from explicitly bound ChatGPT project turns."""

import argparse
import base64
import binascii
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import time
from urllib.parse import urlsplit

CLI = (
    "/opt/homebrew/bin/npx", "--offline", "--no",
    "--package=chrome-devtools-mcp@1.14.0", "--", "chrome-devtools",
)
MAX_PAGES = 5
MAX_IMAGES = 6


def project_route(url):
    parsed = urlsplit(url)
    match = re.fullmatch(r"/g/(g-p-[a-z0-9-]+)/project", parsed.path)
    if (parsed.scheme, parsed.netloc, parsed.query, parsed.fragment) != (
        "https", "chatgpt.com", "", ""
    ) or not match:
        raise ValueError("Expected an exact ChatGPT project URL")
    return match.group(1)


def in_project(url, project, *, home=False):
    parsed = urlsplit(url)
    if (parsed.scheme, parsed.netloc, parsed.query, parsed.fragment) != (
        "https", "chatgpt.com", "", ""
    ):
        return False
    if home and parsed.path == f"/g/{project}/project":
        return True
    match = re.fullmatch(r"/g/([a-z0-9-]+)/c/([a-z0-9-]+)", parsed.path)
    if not match:
        return False
    route = match.group(1)
    return route == project or route.startswith(project + "-")


def validate_manifest(manifest):
    if not isinstance(manifest, dict) or not isinstance(manifest.get("project_url"), str):
        raise ValueError("manifest requires project_url and jobs")
    project = project_route(manifest["project_url"])
    jobs = manifest.get("jobs")
    if not isinstance(jobs, list) or not 1 <= len(jobs) <= MAX_PAGES:
        raise ValueError("Expected 1-5 jobs")
    pages = set()
    for job in jobs:
        if not isinstance(job, dict):
            raise ValueError("Each job must be an object")
        page = job.get("page_id")
        url = job.get("url")
        key = job.get("turn_key")
        count = job.get("expected_count")
        if type(page) is not int or page < 1 or page in pages:
            raise ValueError("page_id must be unique and positive")
        if not isinstance(url, str) or not in_project(url, project):
            raise ValueError("Job URL must be a stable chat in the assigned project")
        if not isinstance(key, str) or not key.strip():
            raise ValueError("Job requires the observed new turn_key")
        if type(count) is not int or not 1 <= count <= MAX_IMAGES:
            raise ValueError("expected_count must be 1-6")
        pages.add(page)
    return jobs


def decode_png(payload, image):
    try:
        data = base64.b64decode(payload["data"], validate=True)
        if payload["type"] != "image/png" or payload["size"] != len(data):
            raise ValueError("PNG MIME or byte length mismatch")
        if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
            raise ValueError("Invalid PNG header")
        w, h = struct.unpack(">II", data[16:24])
        if (w, h) != (image["w"], image["h"]) or not w or not h:
            raise ValueError("PNG dimensions differ from rendered image")
        return data
    except (KeyError, TypeError, binascii.Error, struct.error) as e:
        raise ValueError("Invalid image payload") from e


def bind_turn(job, state):
    if state.get("url") != job["url"] or state.get("turn_key") != job["turn_key"]:
        raise ValueError("Chat or newest turn changed")
    images = state.get("images")
    if not isinstance(images, list) or state.get("ambiguous"):
        raise ValueError("Unrecognized or ambiguous image gallery")
    indices = [im.get("index") for im in images]
    if indices != list(range(1, len(images) + 1)) or len(images) > job["expected_count"]:
        raise ValueError("Unexpected image ordinals or extra outputs")
    return images


def collect_job(job, output, inspect, fetch):
    result = {
        **{k: job[k] for k in ("page_id", "url", "turn_key", "expected_count")},
        "status": "error", "actual_count": 0, "files": [], "errors": [],
    }
    try:
        state = inspect(job)
        images = bind_turn(job, state)
        result.update(actual_count=len(images), idle=bool(state.get("idle")))
    except (ValueError, RuntimeError, OSError) as e:
        result["errors"].append(str(e))
        return result
    for image in images:
        index = image["index"]
        if not image.get("loaded"):
            result["errors"].append(f"Image {index} not loaded")
            continue
        try:
            data = decode_png(fetch(job, index), image)
            name = f'p{job["page_id"]}-{index:02}.png'
            with (output / name).open("xb") as f:
                f.write(data)
            result["files"].append({
                "index": index, "file": name, "bytes": len(data),
                "width": image["w"], "height": image["h"],
                "sha256": hashlib.sha256(data).hexdigest(),
                "square": image["w"] == image["h"],
            })
        except (ValueError, RuntimeError, OSError) as e:
            result["errors"].append(f"Image {index}: {e}")
    if len(result["files"]) != job["expected_count"]:
        result["errors"].append("Expected output count not reached")
    result["status"] = "complete" if not result["errors"] else "incomplete"
    return result


def command(args, timeout=30):
    env = dict(os.environ, CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS="1")
    try:
        p = subprocess.run(args, capture_output=True, text=True, env=env, timeout=timeout)
    except subprocess.TimeoutExpired as e:
        raise RuntimeError("Command timed out; inspect before retrying") from e
    if p.returncode:
        raise RuntimeError(f"{Path(args[0]).name} exited {p.returncode}")
    return p.stdout


def preflight():
    # Never implicitly start/restart a daemon or connect to a different profile.
    status = command([*CLI, "status"])
    pid = re.search(r"\bpid=(\d+)\b", status)
    if not pid or "daemon is running." not in status or "version=1.14.0" not in status:
        raise RuntimeError("Pinned DevTools daemon not running; follow BROWSER_AUTOMATION.md")
    sockets = command(["lsof", "-nP", "-iTCP:9224"]).splitlines()
    listeners = [x.split() for x in sockets if "127.0.0.1:9224 (LISTEN)" in x]
    peers = [x for x in sockets if "127.0.0.1:9224" in x and "(ESTABLISHED)" in x]
    if len(listeners) != 1 or len(peers) != 2 or not any(
        x.split()[1] == pid.group(1) for x in peers
    ):
        raise RuntimeError("Expected exactly one shared loopback CDP connection")
    chrome = command(["ps", "-p", listeners[0][1], "-o", "command="])
    expected_dir = str(Path.home() / "Library/Application Support/Chrome-Agent")
    if f"--user-data-dir={expected_dir} --profile-directory=Default" not in chrome:
        raise RuntimeError("Chrome Agent profile identity mismatch")


def cli_json(*args):
    raw = command([*CLI, *map(str, args), "--output-format=json"])
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        raise RuntimeError("DevTools returned invalid JSON") from e
    if not isinstance(data, dict) or data.get("error"):
        raise RuntimeError("DevTools returned an error; inspect the scoped UI")
    return data


def list_pages():
    result = cli_json("list_pages")
    if result.get("reconnected"):
        raise RuntimeError("DevTools reconnected; repeat workspace preflight")
    try:
        return {p["id"]: p["url"] for p in result["pages"]}
    except (KeyError, TypeError) as e:
        raise RuntimeError("Unknown DevTools page-list format") from e


# Read only the rendered latest turn. Gallery ordinal labels are scoped to that turn.
DOM = r'''
const turns = Array.from(document.querySelectorAll("main [data-turn-key]"));
const latest = turns.at(-1);
const key = latest?.getAttribute("data-turn-key") || null;
const labels = Array.from(document.querySelectorAll("main button"))
  .map(b => b.getAttribute("aria-label") || "");
const entries = latest ? Array.from(latest.querySelectorAll("button"))
  .map(b => ({b, m: (b.getAttribute("aria-label") || "")
    .match(/^(?:Hiển thị ảnh đã tạo|Show generated image) (\d+)$/i)}))
  .filter(x => x.m).map(x => ({index: Number(x.m[1]), img: x.b.querySelector("img")})) : [];
const previews = latest ? Array.from(latest.querySelectorAll('button[data-testid="generated-image-preview"] img')) : [];
let ambiguous = false;
if (!entries.length && previews.length === 1) entries.push({index: 1, img: previews[0]});
else if (!entries.length && previews.length > 1) ambiguous = true;
const imageState = ({index, img}) => ({
  index, loaded: !!img && img.complete && img.naturalWidth > 0 && img.naturalHeight > 0,
  w: img?.naturalWidth || 0, h: img?.naturalHeight || 0
});
'''


def evaluate(page, source):
    result = cli_json(
        "evaluate_script", source, "--pageId", page,
        "--waitForStableDom=false", "--dialogAction=dismiss",
    )
    try:
        message = result["message"]
        fence = chr(96) * 3
        return json.loads(message.split(fence + "json\n", 1)[1].split("\n" + fence, 1)[0])
    except (KeyError, IndexError, TypeError, json.JSONDecodeError) as e:
        raise RuntimeError("Unexpected DevTools script result") from e


def inspect_turn(job):
    spec = json.dumps({"url": job["url"]})
    js = """() => {
const spec = """ + spec + """;
if (location.href !== spec.url) return {error: "Chat URL changed"};
""" + DOM + """
return {
  url: location.href, turn_key: key,
  turn_keys: turns.map(t => t.getAttribute("data-turn-key")),
  idle: labels.some(l => /Bắt đầu Giọng nói|Start voice/i.test(l)) &&
    !labels.some(l => /Dừng|Stop|Rắn săn mồi|Generating|Đang tạo/i.test(l)),
  ambiguous, images: entries.map(imageState)
};
}"""
    data = evaluate(job["page_id"], js)
    if data.get("error"):
        raise ValueError(data["error"])
    return data


def fetch_image(job, index):
    spec = json.dumps({"url": job["url"], "key": job["turn_key"], "index": index})
    js = """async () => {
const spec = """ + spec + """;
if (location.href !== spec.url) return {error: "Chat URL changed"};
""" + DOM + """
if (key !== spec.key || ambiguous) return {error: "Newest turn changed or gallery ambiguous"};
const matches = entries.filter(e => e.index === spec.index);
if (matches.length !== 1 || !imageState(matches[0]).loaded)
  return {error: "Requested ordinal is missing, ambiguous or unloaded"};
const img = matches[0].img;
const source = new URL(img.currentSrc || img.src);
if (source.protocol !== "blob:") return {error: "Rendered image is not a local blob"};
const response = await fetch(source.href);
if (!response.ok) return {error: "Rendered blob unavailable"};
const blob = await response.blob();
const data = await new Promise((resolve, reject) => {
  const reader = new FileReader();
  reader.onload = () => resolve(reader.result);
  reader.onerror = reject;
  reader.readAsDataURL(blob);
});
return {type: blob.type, size: blob.size, data: data.split(",")[1]};
}"""
    data = evaluate(job["page_id"], js)
    if data.get("error"):
        raise ValueError(data["error"])
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    inspect = sub.add_parser("inspect", help="Inspect assigned project pages; read-only")
    inspect.add_argument("--project", required=True)
    inspect.add_argument("--pages", nargs="+", type=int, required=True)
    collect = sub.add_parser("collect", help="Capture loaded images from bound newest turns")
    collect.add_argument("--manifest", type=Path, required=True)
    collect.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        preflight()
        pages = list_pages()
        if args.action == "inspect":
            project = project_route(args.project)
            if not 1 <= len(args.pages) <= MAX_PAGES or len(set(args.pages)) != len(args.pages):
                raise ValueError("Expected 1-5 distinct assigned pages")
            if not all(p in pages and in_project(pages[p], project, home=True) for p in args.pages):
                raise ValueError("One or more assigned pages are outside the project")
            jobs = [{"page_id": p, "url": pages[p]} for p in args.pages]
            with concurrent.futures.ThreadPoolExecutor(max_workers=len(jobs)) as pool:
                states = list(pool.map(inspect_turn, jobs))
            print(json.dumps([{"page_id": j["page_id"], **s} for j, s in zip(jobs, states)], indent=2))
            return 0
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        jobs = validate_manifest(manifest)
        if not all(pages.get(j["page_id"]) == j["url"] for j in jobs):
            raise ValueError("Assigned page IDs or chat URLs changed; rediscover them")
        output = args.output.expanduser()
        output.mkdir(exist_ok=False)
        started = time.monotonic()
        with concurrent.futures.ThreadPoolExecutor(max_workers=len(jobs)) as pool:
            results = list(pool.map(lambda j: collect_job(j, output, inspect_turn, fetch_image), jobs))
        files = [f for r in results for f in r["files"]]
        hashes = {f["sha256"] for f in files}
        report = {
            "status": "complete" if all(r["status"] == "complete" for r in results) else "incomplete",
            "expected": sum(j["expected_count"] for j in jobs),
            "downloaded": len(files), "unique_sha256": len(hashes),
            "bytes": sum(f["bytes"] for f in files),
            "elapsed_seconds": round(time.monotonic() - started, 3),
            "jobs": results,
        }
        (output / "capture.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({k: v for k, v in report.items() if k != "jobs"}, indent=2))
        print(f"Manifest: {output / 'capture.json'}")
        return 0 if report["status"] == "complete" else 2
    except (ValueError, RuntimeError, OSError) as e:
        print(f"capture: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
