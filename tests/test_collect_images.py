import base64
import hashlib
import struct
import tempfile
import unittest
from pathlib import Path

from scripts.collect_images import bind_turn, collect_job, decode_png, validate_manifest

PROJECT = "https://chatgpt.com/g/g-p-example/project"
URL = "https://chatgpt.com/g/g-p-example-image/c/chat-id"
JOB = {"page_id": 23, "url": URL, "turn_key": "new-turn", "expected_count": 2}
# The transport checks the PNG header; full image decoding belongs to pixel QA.
PNG = b"\x89PNG\r\n\x1a\n" + struct.pack(">I4sII", 13, b"IHDR", 1254, 1254)
IMAGE = {"index": 1, "loaded": True, "w": 1254, "h": 1254}
PAYLOAD = {"type": "image/png", "size": len(PNG), "data": base64.b64encode(PNG).decode()}


def state(*images, key="new-turn", url=URL):
    return {"url": url, "turn_key": key, "idle": True, "images": list(images)}


class CollectImagesTests(unittest.TestCase):
    def test_decode_valid_png_without_reencoding(self):
        self.assertEqual(decode_png(PAYLOAD, IMAGE), PNG)

    def test_reject_size_or_dimensions_mismatch(self):
        for payload, image in (
            ({**PAYLOAD, "size": len(PNG) + 1}, IMAGE),
            (PAYLOAD, {**IMAGE, "w": 1024}),
            ({**PAYLOAD, "type": "image/jpeg"}, IMAGE),
            ({**PAYLOAD, "data": "bad base64"}, IMAGE),
        ):
            with self.subTest(payload=payload, image=image), self.assertRaises(ValueError):
                decode_png(payload, image)

    def test_bind_exact_current_turn(self):
        self.assertEqual(bind_turn(JOB, state(IMAGE)), [IMAGE])
        for stale in (state(IMAGE, key="old-turn"), state(IMAGE, url=URL + "-other")):
            with self.assertRaises(ValueError):
                bind_turn(JOB, stale)

    def test_duplicate_ordinals_fail_closed(self):
        with self.assertRaises(ValueError):
            bind_turn(JOB, state(IMAGE, IMAGE))

    def test_collect_partial_preserves_bytes_and_reports_incomplete(self):
        with tempfile.TemporaryDirectory() as d:
            result = collect_job(JOB, Path(d), lambda _: state(IMAGE), lambda *_: PAYLOAD)
            self.assertEqual(result.get("status"), "incomplete")
            self.assertEqual(result.get("actual_count"), 1)
            self.assertEqual(result["files"][0]["sha256"], hashlib.sha256(PNG).hexdigest())
            self.assertEqual((Path(d) / "p23-01.png").read_bytes(), PNG)

    def test_stale_turn_never_fetches(self):
        calls = []
        with tempfile.TemporaryDirectory() as d:
            result = collect_job(JOB, Path(d), lambda _: state(IMAGE, key="old-turn"),
                                 lambda *a: calls.append(a))
            self.assertEqual(result.get("status"), "error")
            self.assertEqual(calls, [])
            self.assertEqual(list(Path(d).iterdir()), [])

    def test_validate_manifest_limits_and_scope(self):
        valid = {"project_url": PROJECT, "jobs": [JOB]}
        self.assertEqual(validate_manifest(valid), [JOB])
        for jobs in ([JOB, JOB], [{**JOB, "expected_count": 7}],
                     [{**JOB, "url": "https://example.com/c/chat-id"}],
                     [{**JOB, "url": "https://chatgpt.com/g/g-p-other/c/chat-id"}]):
            with self.assertRaises(ValueError):
                validate_manifest({**valid, "jobs": jobs})


if __name__ == "__main__":
    unittest.main()
