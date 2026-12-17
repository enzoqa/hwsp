"""Compare a locked dialogue list with planned captions and exported recordings."""

import argparse
import json
from pathlib import Path
import subprocess

import numpy as np

from check_opening import RATE, decode


def check_take(mix, take, start):
    """Find a small timing shift, then compare the complete line and its ending."""
    offset = round(start * RATE)
    left = max(0, offset - RATE // 5)
    window = mix[left:offset + len(take) + RATE // 5]
    if not len(take) or len(window) < len(take) or not np.any(take):
        raise ValueError("silent take or missing audio")
    # Cross-correlate the unpadded take over valid positions in the mix window.
    size = len(window)
    corr = np.fft.irfft(np.fft.rfft(window) * np.fft.rfft(take, size).conj(), size)
    pos = int(np.argmax(corr[:size - len(take) + 1]))
    delay = (left + pos - offset) / RATE
    actual = window[pos:pos + len(take)]
    active = np.flatnonzero(np.abs(take) >= np.max(np.abs(take)) * 0.05)
    end = active[-1] + 1
    tail = slice(max(0, end - RATE // 2), end)
    for region in (slice(None), tail):
        a, b = actual[region], take[region]
        score = np.dot(a, b) / max(np.linalg.norm(a) * np.linalg.norm(b), 1e-12)
        if score < 0.4 or abs(delay) > 0.08:
            raise ValueError(f"review mix (correlation {score:.2f}, offset {delay:+.3f} s)")


def check(film, project, script):
    plan = json.loads((project / "plan.json").read_text(encoding="utf-8"))
    lines = [row.split("|", 2) for row in script.read_text(encoding="utf-8-sig").splitlines()
             if row.strip()]
    voices = plan["voices"]
    if not lines or len(lines) != len(voices):
        raise ValueError(f"{len(lines)} scripted lines, {len(voices)} planned takes")
    captions = "".join(c["text"].replace("\n", "") for c in plan["captions"])
    for (key, role, words), voice in zip(lines, voices):
        if (key, role) != (voice["key"], voice["role"]) or not words:
            raise ValueError(f"{key}: check line order, speaker or empty text")
        if not captions.startswith(words):
            raise ValueError(f"{key}: captions differ from the source line {words!r}")
        captions = captions[len(words):]
    if captions:
        raise ValueError("unexpected extra dialogue captions")

    mix = decode(film, max(v["start"] + v["length"] for v in voices) + 1)
    for voice in voices:
        key = voice["key"]
        take = decode(project / "voice" / f"{key}.wav", voice["length"] + 1)
        try:
            check_take(mix, take, voice["start"])
        except ValueError as exc:
            raise ValueError(f"{key} at {voice['start']:.2f} s: {exc}") from exc
    print(f"Matched {len(lines)} planned lines and recordings. Last line: {lines[-1][2]}")
    print("Listen for wording and tone. Check rendered subtitles and lip sync visually.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film", type=Path)
    parser.add_argument("project", type=Path)
    parser.add_argument("script", type=Path, help="locked UTF-8 key|role|text file")
    args = parser.parse_args()
    try:
        check(args.film, args.project, args.script)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Dialogue check incomplete: {exc}\n")
