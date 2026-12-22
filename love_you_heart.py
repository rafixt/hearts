#!/usr/bin/env python3
"""
Love You Heart - Termux edition.

"I love you" written in many languages and scripts flies in from a
scattered cloud, settles into a heart, and the heart slowly turns
while white glitter flashes on it.

    python love_you_heart.py
    python love_you_heart.py --name "Rafi"

No packages needed - pure Python. Stop with Ctrl + C.

Termux adaptation inspired by the Love-you-heart project by
Biswajit Sahoo (@neutron.py):
https://github.com/Biswajit-sahoo-code/Py-animation
(The original renders an MP4 on PC; this one runs live in Termux.)
"""

import argparse
import math
import random
import shutil
import sys
import time

FPS = 20
PHRASES = [
    "I love you", "ভালোবাসি", "मैं तुमसे प्यार करता हूँ", "أحبك",
    "Te amo", "Je t'aime", "愛してる", "사랑해", "Я люблю тебя",
    "Ich liebe dich", "Ti amo", "Eu te amo", "Seni seviyorum",
    "我爱你", "دوستت دارم", "میں تم سے محبت کرتا ہوں", "Ik hou van je",
    "Kocham cię", "Szeretlek", "Te iubesc", "Σ' αγαπώ", "אני אוהב אותך",
]
PINKS = [(255, 90, 160), (255, 130, 190), (255, 170, 215),
         (240, 80, 140), (255, 200, 230)]


def heart_point(t):
    x = 16 * math.sin(t) ** 3
    y = (13 * math.cos(t) - 5 * math.cos(2 * t)
         - 2 * math.cos(3 * t) - math.cos(4 * t))
    return x / 17.0, -y / 17.0


def main():
    ap = argparse.ArgumentParser(description="Love-you heart in Termux")
    ap.add_argument("--name", default="",
                    help="show this name under the heart")
    ap.add_argument("--fps", type=float, default=FPS)
    ap.add_argument("--duration", type=float, default=0,
                    help="stop after this many seconds (0 = loop)")
    ap.add_argument("--frames", type=int, default=0,
                    help="show only this many frames (for testing)")
    args = ap.parse_args()

    term = shutil.get_terminal_size((80, 24))
    cols, rows = term.columns, term.lines
    rng = random.Random(5)

    # Target spots: several rings inside the heart outline.
    targets = []
    for ring, count in ((1.0, 26), (0.78, 20), (0.56, 15), (0.34, 9)):
        for i in range(count):
            tt = i / count * math.tau + ring
            hx, hy = heart_point(tt)
            targets.append((hx * ring, hy * ring))
    words = []
    for i, (hx, hy) in enumerate(targets):
        words.append({
            "text": PHRASES[i % len(PHRASES)],
            "home": (hx, hy),
            "start": (rng.uniform(-1.4, 1.4), rng.uniform(-1.2, 1.2)),
            "delay": rng.random() * 0.5,
            "colour": PINKS[i % len(PINKS)],
        })
    glitter = [(rng.random(), rng.random(), rng.random())
               for _ in range(60)]

    out = sys.stdout.buffer
    is_tty = sys.stdout.isatty()
    frame_no = 0
    try:
        if is_tty:
            out.write(b"\033[?1049h\033[?25l")
        start = time.monotonic()
        while True:
            t = time.monotonic() - start
            grid = [[" "] * cols for _ in range(rows)]
            colours = [[None] * cols for _ in range(rows)]
            cx, cy = cols / 2, rows / 2 - 1
            scale = min(cols * 0.44, rows * 1.0)
            turn = math.cos(t * 0.35)          # slow turning
            beat = 1 + 0.04 * max(0.0, math.sin(t * 3.6)) ** 3

            for w in words:
                p = max(0.0, min(1.0, (t / 5.0 - w["delay"]) / (1 - w["delay"])))
                ease = 1 - (1 - p) ** 3
                hx = w["start"][0] + (w["home"][0] * turn - w["start"][0]) * ease
                hy = w["start"][1] + (w["home"][1] - w["start"][1]) * ease
                x = int(round(cx + hx * scale * beat - len(w["text"]) / 2))
                y = int(round(cy + hy * scale * 0.52 * beat))
                if 0 <= y < rows:
                    for i, ch in enumerate(w["text"]):
                        if 0 <= x + i < cols:
                            grid[y][x + i] = ch
                            colours[y][x + i] = w["colour"]

            for gx, gy, phase in glitter:
                if math.sin(t * 3 + phase * 12) > 0.86:
                    ix, iy = int(gx * cols), int(gy * rows)
                    if 0 <= ix < cols and 0 <= iy < rows:
                        grid[iy][ix] = "✦"
                        colours[iy][ix] = (255, 255, 255)

            if args.name and t > 5:
                text = f"♥ {args.name} ♥"
                x0 = int(cx - len(text) / 2)
                for i, ch in enumerate(text):
                    if 0 <= x0 + i < cols:
                        grid[rows - 3][x0 + i] = ch
                        colours[rows - 3][x0 + i] = (255, 180, 220)

            lines = []
            for y in range(rows):
                parts, last = [], None
                for x in range(cols):
                    c = colours[y][x]
                    if c and grid[y][x] != " ":
                        esc = f"\033[38;2;{c[0]};{c[1]};{c[2]}m"
                        if esc != last:
                            parts.append(esc)
                            last = esc
                    parts.append(grid[y][x])
                parts.append("\033[0m")
                lines.append("".join(parts))
            if is_tty:
                out.write(b"\033[H")
            out.write("\r\n".join(lines).encode())
            if not is_tty:
                out.write(b"\n")
            out.flush()
            frame_no += 1
            if args.frames and frame_no >= args.frames:
                break
            if args.duration and t >= args.duration:
                break
            delay = start + frame_no / args.fps - time.monotonic()
            if delay > 0:
                time.sleep(delay)
    except KeyboardInterrupt:
        pass
    finally:
        if is_tty:
            out.write(b"\033[?25h\033[?1049l")
            out.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
