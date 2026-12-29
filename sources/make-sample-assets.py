#!/usr/bin/env python3
"""Make the project's own sounds and images for the sample games.

Copyright (C) 2026 taiyaki046. SPDX-License-Identifier: GPL-2.0-or-later

The games used sounds and images whose redistribution rights could not be
confirmed. This script replaces them with sounds synthesized from plain
waveforms and images drawn from shapes; nothing is read from another file. Each
file keeps its name, its size in pixels and its length in samples (point.rsf is
shorter), so the games' programs are unchanged.

RSF: 8-byte header (format 0x0100, sample count, rate 8000, mode 0, all
big-endian) then unsigned 8-bit PCM. RGF: width, height, then rows of
(width + 7) // 8 bytes, least significant bit = leftmost pixel, 1 = black.

  python3 make-sample-assets.py <the folder that holds the games' folders>
"""
import math
import struct
import sys
from pathlib import Path

RATE = 8000

# C4 to C5, named as in the Stack game (ra = la)
SCALE = {"do": 261.63, "re": 293.66, "mi": 329.63, "fa": 349.23,
         "so": 392.00, "ra": 440.00, "si": 493.88, "do2": 523.25}


class Noise:
    """Deterministic white noise in [-1, 1] (32-bit LCG)."""

    def __init__(self, seed):
        self.state = seed

    def __call__(self):
        self.state = (self.state * 1664525 + 1013904223) & 0xFFFFFFFF
        return self.state / 0x7FFFFFFF - 1.0


def tone(count, freq, peak, decay, harmonics=(1.0,), attack=0.005, glide=0.0):
    """A plucked tone: fast attack, exponential decay, optional pitch glide (octaves/s)."""
    out, phase = [], 0.0
    for i in range(count):
        t = i / RATE
        f = freq * 2 ** (glide * t)
        phase += 2 * math.pi * f / RATE
        env = min(1.0, t / attack) * math.exp(-t / decay)
        wave = sum(a * math.sin((k + 1) * phase) for k, a in enumerate(harmonics))
        out.append(peak * env * wave / sum(harmonics))
    return out


def burst(count, peak, decay, seed):
    noise, last = Noise(seed), 0.0
    out = []
    for i in range(count):
        last = 0.6 * last + 0.4 * noise()  # soften the hiss
        out.append(peak * math.exp(-i / RATE / decay) * last)
    return out


def melody(count, notes, peak, harmonics, decay):
    """notes: (start seconds, frequency, length seconds); overlapping notes add."""
    out = [0.0] * count
    for start, freq, length in notes:
        first = int(start * RATE)
        part = tone(min(int(length * RATE), count - first), freq, peak, decay, harmonics)
        for i, v in enumerate(part):
            out[first + i] += v
    return fade_out(out, 0.02)


def mix(*parts):
    return [sum(p[i] if i < len(p) else 0.0 for p in parts) for i in range(max(map(len, parts)))]


def fade_out(samples, seconds):
    n = min(len(samples), int(seconds * RATE))
    for i in range(n):
        samples[-1 - i] *= i / n
    return samples


def rsf(samples):
    data = bytes(max(0, min(255, round(128 + 127 * max(-1.0, min(1.0, v))))) for v in samples)
    return struct.pack(">HHHH", 0x0100, len(data), RATE, 0) + data


def sounds():
    # Lengths in samples match the files they replace, but for point.rsf.
    made = {}
    bell = (1.0, 0.5, 0.25, 0.12)
    for name, freq in SCALE.items():
        count = {"do": 5214, "re": 5203, "mi": 5185, "fa": 5185, "so": 5203,
                 "ra": 5230, "si": 5194, "do2": 5221}[name]
        made[f"Stack1_6/{name}.rsf"] = fade_out(tone(count, freq, 0.85, 0.22, bell), 0.03)
    made["PaddleBrick0_10/Paddle SE 1.rsf"] = fade_out(tone(2018, 880, 0.35, 0.04, (1.0, 0.3)), 0.01)
    made["PaddleBrick0_10/tennis.rsf"] = fade_out(mix(tone(2004, 520, 0.8, 0.05, (1.0, 0.4), glide=-2.0),
                                               burst(2004, 0.5, 0.008, 7)), 0.01)
    made["Stack1_6/brick drop.rsf"] = fade_out(mix(tone(1119, 170, 0.45, 0.05, (1.0, 0.5), glide=-3.0),
                                                   burst(1119, 0.25, 0.01, 11)), 0.01)
    square = (1.0, 0.0, 0.33, 0.0, 0.2)
    made["Stack1_6/gameover.rsf"] = melody(6478, [(0.0, 392.00, 0.27), (0.27, 329.63, 0.27),
                                                  (0.54, 261.63, 0.27)], 0.7, square, 0.25)
    made["BallGame3_0/game over.rsf"] = melody(
        27614, [(0.0, 523.25, 0.4), (0.4, 493.88, 0.4), (0.8, 440.00, 0.4), (1.2, 392.00, 0.4),
                (1.6, 349.23, 0.3), (1.9, 329.63, 0.3), (2.2, 293.66, 0.3), (2.5, 261.63, 0.95)],
        0.7, bell, 0.35)
    # Heard at every ball, so it is over before the next one.
    made["BallGame3_0/point.rsf"] = fade_out(tone(800, 1245, 0.6, 0.03, (1.0, 0.0, 0.25)), 0.01)
    made["PaddleBrick0_10/Start up.rsf"] = melody(
        8378, [(0.0, 392.00, 1.05), (0.15, 523.25, 0.9), (0.3, 659.26, 0.75), (0.45, 783.99, 0.6)],
        0.35, bell, 0.4)
    made["BallGame3_0/Okay.rsf"] = melody(
        4293, [(0.0, 659.26, 0.16), (0.14, 880.00, 0.40)], 0.75, bell, 0.15)
    return {path: rsf(samples) for path, samples in made.items()}


def rgf(width, height, black):
    stride = (width + 7) // 8
    data = bytearray(stride * height)
    for y in range(height):
        for x in range(width):
            if black(x + 0.5, y + 0.5):
                data[y * stride + x // 8] |= 1 << (x % 8)
    return bytes([width, height]) + bytes(data)


def rounded_box(x, y, left, top, right, bottom, radius):
    """Distance outside a rounded rectangle (negative inside)."""
    dx = max(left + radius - x, 0.0, x - (right - radius))
    dy = max(top + radius - y, 0.0, y - (bottom - radius))
    return math.hypot(dx, dy) - radius


def segment(x, y, ax, ay, bx, by):
    vx, vy = bx - ax, by - ay
    t = max(0.0, min(1.0, ((x - ax) * vx + (y - ay) * vy) / (vx * vx + vy * vy)))
    return math.hypot(x - ax - t * vx, y - ay - t * vy)


def decline(x, y):
    # A rounded button with a cross.
    edge = rounded_box(x, y, 0.5, 0.5, 23.5, 15.5, 4.0)
    cross = min(segment(x, y, 8, 4, 16, 12), segment(x, y, 16, 4, 8, 12))
    return -1.2 < edge <= 0 or cross < 0.9


def play(x, y):
    # A ring with a right-pointing triangle.
    r = math.hypot(x - 8, y - 8)
    inside = x >= 6 and abs(y - 8) <= (11.5 - x) * 0.62
    return 6.6 <= r <= 7.9 or inside


def neutral(x, y):
    # Two calm eyes: oval outlines with round pupils and a small highlight.
    for cx in (48, 130):
        e = math.hypot((x - cx) / 36, (y - 62) / 30)
        if 0.9 <= e <= 1.0:
            return True
        if math.hypot(x - cx - 2, y - 66) <= 13:
            return math.hypot(x - cx + 3, y - 61) > 4
    return False


def images():
    return {"PaddleBrick0_10/Decline 1.rgf": rgf(24, 16, decline),
            "PaddleBrick0_10/Play.rgf": rgf(16, 16, play),
            "PaddleBrick0_10/Neutral.rgf": rgf(178, 128, neutral),
            "BallGame3_0/Neutral.rgf": rgf(178, 128, neutral)}


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    root = Path(sys.argv[1])
    for path, data in {**sounds(), **images()}.items():
        target = root / path
        if not target.parent.is_dir():
            raise SystemExit(f"missing project folder: {target.parent}")
        target.write_bytes(data)
        print(f"{path}: {len(data)} bytes")


if __name__ == "__main__":
    main()
