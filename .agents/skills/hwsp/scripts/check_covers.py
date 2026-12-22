"""Check the default HWSP cover dimensions and report margins without editing images."""

import argparse
import json
from pathlib import Path
import subprocess


def check(path, ratio):
    raw = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height", "-of", "json", str(path.resolve()),
    ])
    stream = json.loads(raw)["streams"][0]
    width, height = stream["width"], stream["height"]
    x, y = ratio
    if width <= 0 or height <= 0 or width * y != height * x:
        print(f"{path}: {width}×{height}, expected {x}:{y}. Recompose before delivery.")
        return False
    print(f"{path}: {width}×{height} fits {x}:{y}. Inspect the headline, figures and "
          f"props visually. Suggested margins per side: {(width + 9) // 10}px left/right, "
          f"{(height + 9) // 10}px top/bottom.")
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--landscape", type=Path, help="4:3 cover")
    parser.add_argument("--portrait", type=Path, help="3:4 cover")
    args = parser.parse_args()
    if not (args.landscape or args.portrait):
        parser.error("provide --landscape, --portrait or both")
    status = 0
    for path, ratio in ((args.landscape, (4, 3)), (args.portrait, (3, 4))):
        if path is None:
            continue
        try:
            if not check(path, ratio):
                status = max(status, 1)
        except (OSError, subprocess.CalledProcessError, ValueError, KeyError, IndexError) as exc:
            print(f"{path}: unable to check dimensions ({exc})")
            status = 2
    return status


if __name__ == "__main__":
    raise SystemExit(main())
