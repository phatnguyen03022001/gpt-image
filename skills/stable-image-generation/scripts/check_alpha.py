"""Verify that PNG/WebP still images contain clear and visible pixels."""
import argparse
from pathlib import Path
import shutil
import subprocess


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", nargs="+", type=Path)
    inputs = parser.parse_args().images
    magick = shutil.which("magick")
    if not magick:
        parser.exit(2, "NOT VERIFIED: ImageMagick (magick) is not available.\n")

    failed = False
    for path in inputs:
        try:
            codec = path.suffix.lower().lstrip(".")
            if codec not in {"png", "webp"}:
                raise ValueError("expected a .png or .webp original/export")
            with path.open("rb") as source:
                result = subprocess.run(
                    [magick, f"{codec}:-", "-alpha", "extract",
                     "-format", "%[fx:minima==0] %[fx:maxima>0]\\n", "info:"],
                    stdin=source, capture_output=True, text=True, check=True,
                    timeout=30,
                )
            lines = result.stdout.splitlines()
            if lines != ["1 1"]:
                raise ValueError("expected one still image with clear and visible pixels")
            print(f"PASS {path}")
        except (OSError, ValueError, subprocess.SubprocessError) as error:
            print(f"FAIL {path}: {error}")
            failed = True
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
