"""Estimate first-line onset in an export using its isolated recording."""

import argparse
import subprocess

import numpy as np


RATE = 8000


def decode(path, seconds=6):
    # Preserve an initial audio offset relative to the container start.
    raw = subprocess.check_output([
        "ffmpeg", "-nostdin", "-v", "error", "-copyts", "-start_at_zero",
        "-i", path, "-map", "0:a:0", "-t", str(seconds), "-ac", "1",
        "-af", f"aresample={RATE}:first_pts=0,highpass=f=100",
        "-f", "f32le", "-",
    ])
    return np.frombuffer(raw, dtype="<f4").astype(float)


def locate(mix, line):
    # Find the first active 10 ms block in the clean take, ignoring low noise.
    block = RATE // 100
    levels = np.linalg.norm(line[:len(line) // block * block].reshape(-1, block), axis=1)
    if not levels.size or levels.max() < 1e-5:
        raise ValueError("Empty or silent reference")
    start = int(np.argmax(levels >= levels.max() * 0.04)) * block
    ref = line[start:start + RATE]
    if len(ref) < RATE // 5 or len(mix) < len(ref):
        raise ValueError("Insufficient audio to match")

    # Normalize each candidate window so a loud music cue cannot win on level.
    power = np.cumsum(np.r_[0.0, mix * mix])
    energy = power[len(ref):] - power[:-len(ref)]
    scores = np.correlate(mix, ref, mode="valid") / (
        np.linalg.norm(ref) * np.sqrt(np.maximum(energy, 1e-12))
    )
    best = int(np.argmax(scores))
    if scores[best] < 0.4:
        raise ValueError("Weak match")
    return best / RATE, scores[best]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film")
    parser.add_argument("isolated_line")
    args = parser.parse_args()
    try:
        onset, score = locate(decode(args.film), decode(args.isolated_line))
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        parser.exit(2, f"Inconclusive ({exc}). Check the opening by ear.\n")
    late = onset > 0.3
    print(f"Estimated onset {onset:.3f} s, correlation {score:.2f}. "
          f"{'After' if late else 'Within'} 0.3 s. Confirm the first word by ear.")
    return int(late)


if __name__ == "__main__":
    raise SystemExit(main())
