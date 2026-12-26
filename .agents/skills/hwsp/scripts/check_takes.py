"""Check every isolated dialogue recording before timing the film."""

import argparse
from array import array
from pathlib import Path
import subprocess


def read_lines(script):
    rows = [row.split("|", 2) for row in script.read_text(encoding="utf-8-sig").splitlines()
            if row.strip()]
    if not rows or any(len(row) != 3 for row in rows):
        raise ValueError("expected one key|role|text row per spoken line")
    if len({row[0] for row in rows}) != len(rows):
        raise ValueError("duplicate script keys")
    for key, role, text in rows:
        if not key.strip() or Path(key).name != key or not role.strip() or not text.strip():
            raise ValueError(f"invalid key or empty speaker/text: {key!r}")
    return rows


def audio_issue(path):
    result = subprocess.run([
        "ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(path),
        "-map", "0:a:0", "-ar", "16000", "-ac", "1", "-f", "s16le", "-",
    ], capture_output=True)
    if result.returncode or not result.stdout:
        return "empty or undecodable"
    pcm = array("h", result.stdout)
    if max(map(abs, pcm)) < 32:
        return "silent or extremely quiet"
    return None


def check_files(lines, folder, *, zero_based=False, decode=True):
    problems = []
    for i, (key, role, words) in enumerate(lines):
        path = folder / (f"line{i}.wav" if zero_based else f"{key}.wav")
        issue = "missing" if not path.is_file() else (audio_issue(path) if decode else None)
        if issue:
            problems.append(f"{key} | {role} | {words} | {path.name}: {issue}")
    if problems:
        raise ValueError(f"{len(problems)}/{len(lines)} takes need review in {folder}:\n"
                         + "\n".join(problems))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", type=Path, help="UTF-8 key|role|text list")
    parser.add_argument("folder", type=Path, help="directory of isolated WAVs")
    parser.add_argument("--zero-based", action="store_true",
                        help="use line0.wav, line1.wav, ... in script order")
    args = parser.parse_args()
    try:
        rows = read_lines(args.script)
        check_files(rows, args.folder, zero_based=args.zero_based)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Dialogue preflight failed: {exc}\n")
    print(f"Found {len(rows)} decodable, non-silent takes. Verify words and tones by ear.")
