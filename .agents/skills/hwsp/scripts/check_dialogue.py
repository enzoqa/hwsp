"""Compare a locked dialogue list with planned captions and exported recordings."""

import argparse
import json
import math
from pathlib import Path
import subprocess

import numpy as np

from check_opening import RATE, decode
from check_takes import check_files, read_lines


def check_take(mix, take, start):
    """Find a small timing shift, then compare the complete line and its ending."""
    offset = round(start * RATE)
    left = max(0, offset - RATE // 5)
    window = mix[left:offset + len(take) + RATE // 5]
    if not len(take) or len(window) < len(take) or not np.any(take):
        raise ValueError("silent take or missing audio")
    if not (np.isfinite(take).all() and np.isfinite(window).all()):
        raise ValueError("invalid audio samples")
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


def check_captions(lines, voices, cues, strict=False):
    """Allow only a Chinese comma omitted at a caption or display-line break."""
    text = ""
    boundaries = set()
    spans = []
    for cue in cues:
        first = len(text)
        for part in cue["text"].splitlines():
            boundaries.add(len(text))
            text += part
        if first == len(text):
            raise ValueError("empty dialogue caption")
        spans.append((first, len(text), cue))

    pos = 0
    omissions = []
    for (key, _, words), voice in zip(lines, voices):
        first = pos
        for i, char in enumerate(words):
            if text.startswith(char, pos):
                pos += 1
            elif (not strict and char == "，" and pos in boundaries
                  and 0 < i < len(words) - 1 and words[i - 1] != "，"):
                omissions.append(key)
            else:
                raise ValueError(f"{key}: caption mismatch at character {i+1}, "
                                 f"expected {char!r}, found {text[pos:pos+1]!r}")
        for left, right, cue in spans:
            if left >= pos or right <= first:
                continue
            if cue.get("key", key) != key:
                raise ValueError(f"{key}: caption belongs to another line")
            if "start" in cue and "end" in cue:
                if not (cue["start"] < cue["end"] and cue["end"] > voice["start"]
                        and cue["start"] < voice["start"] + voice["length"]):
                    raise ValueError(f"{key}: caption outside spoken line")
    if pos != len(text):
        raise ValueError("unexpected extra dialogue captions")
    return omissions


def check(film, project, script, strict=False):
    plan = json.loads((project / "plan.json").read_text(encoding="utf-8"))
    lines = read_lines(script)
    voices = plan["voices"]
    if not plan.get("captions"):
        raise ValueError("no planned dialogue captions to compare")
    if len(lines) != len(voices):
        raise ValueError(f"{len(lines)} scripted lines, {len(voices)} planned takes")
    keyed = ["key" in voice for voice in voices]
    if any(keyed) and not all(keyed):
        raise ValueError("mixed keyed and unkeyed takes")
    if not any(keyed):
        print("No take IDs. Checking script order, roles and numbered audio files.")
    previous = -1
    for (key, role, _), voice in zip(lines, voices):
        if (key, role) != (voice.get("key", key), voice["role"]):
            raise ValueError(f"{key}: check line order or speaker")
        start, length = voice["start"], voice["length"]
        if not (math.isfinite(start) and start >= 0 and start >= previous
                and math.isfinite(length) and length > 0):
            raise ValueError(f"{key}: invalid or unordered voice timing")
        previous = start
    omissions = check_captions(lines, voices, plan["captions"], strict)
    if omissions:
        print(f"Caption breaks omit {len(omissions)} Chinese comma(s) on: "
              + ", ".join(omissions))

    # Use a single set of final recordings. Never mix in stale raw takes.
    folder = project / "voice"
    if not folder.exists():
        folder = project / "raw"
        print("Using raw/ recordings. Confirm they are the final takes.")
    check_files(lines, folder, decode=False)

    mix = decode(film, max(v["start"] + v["length"] for v in voices) + 1)
    for (key, _, _), voice in zip(lines, voices):
        take = decode(folder / f"{key}.wav", voice["length"] + 1)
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
    parser.add_argument("--strict-punctuation", action="store_true",
                        help="require Chinese commas even at caption breaks")
    args = parser.parse_args()
    try:
        check(args.film, args.project, args.script, args.strict_punctuation)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Dialogue check incomplete: {exc}\n")
