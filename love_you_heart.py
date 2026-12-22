#!/usr/bin/env python3
"""
Love You Heart - Termux edition.

"I love you" written in many languages and scripts flies in from a
scattered cloud, settles into a heart, and the heart slowly turns
while white glitter flashes on it.

    python love_you_heart.py
    python love_you_heart.py --name "Rafi"

No packages needed - pure Python. Stop with Ctrl + C.

"""

import argparse
import math
import random
import shutil
import sys
import time

FPS = 20
PHRASES = [
    "I love you", "Bhalobashi", "Te amo", "Je t'aime", "Ti amo",
    "Eu te amo", "Ahibbuk", "Kocham cie", "Szeretlek", "Te iubesc",
]
PINKS = [(255, 90, 160), (255, 130, 190), (255, 170, 215),
         (240, 80, 140), (255, 200, 230)]

def heart_point(t):
    x = 16 * math.sin(t) ** 3
    y = (13 * math.cos(t) - 5 * math.cos(2 * t)
         - 2 * math.cos(3 * t) - math.cos(4 * t))
    return x / 17.0, -y / 17.0


def draw_signature(out):
    """White RAFIxT box in the bottom-right corner."""
    term = shutil.get_terminal_size((80, 24))
    box = ["╭──────────╮", "│  RAFIxT  │", "╰──────────╯"]
    x = max(1, term.columns - len(box[0]))
    y = max(1, term.lines - 3)
    seq = "".join(
        f"\033[{y + i};{x}H\033[38;2;255;255;255m{line}"
        for i, line in enumerate(box))
    out.write((seq + "\033[0m").encode("utf-8"))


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
    for ring, count in ((1.0, 16), (0.74, 11), (0.48, 7)):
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
            cx, cy = cols / 2, rows / 2
            scale = min(cols * 0.44, rows * 1.0)
            turn = 0.78 + 0.22 * math.cos(t * 0.35)   # gentle sway, never flips flat
            beat = 1 + 0.04 * max(0.0, math.sin(t * 3.6)) ** 3

            # Heart outline first, so the shape reads clearly.
            for ring, ch, colour in ((1.0, "●", (255, 90, 160)),
                                     (0.74, "·", (200, 80, 140)),
                                     (0.48, "·", (160, 70, 120))):
                for i in range(160):
                    tt = i / 160 * math.tau
                    hx, hy = heart_point(tt)
                    ix = int(round(cx + hx * ring * turn * scale * beat))
                    iy = int(round(cy + hy * ring * scale * 0.52 * beat))
                    if 0 <= ix < cols and 0 <= iy < rows:
                        grid[iy][ix] = ch
                        colours[iy][ix] = colour

            placed = []
            for w in words:
                p = max(0.0, min(1.0, (t / 5.0 - w["delay"]) / (1 - w["delay"])))
                ease = 1 - (1 - p) ** 3
                hx = w["start"][0] + (w["home"][0] * turn - w["start"][0]) * ease
                hy = w["start"][1] + (w["home"][1] - w["start"][1]) * ease
                x = int(round(cx + hx * scale * beat - len(w["text"]) / 2))
                y = int(round(cy + hy * scale * 0.52 * beat))
                if not (0 <= y < rows and 0 <= x and x + len(w["text"]) <= cols):
                    continue
                if any(abs(y - py) < 2 and x < px + pw + 1 and px < x + len(w["text"]) + 1
                       for px, py, pw in placed):
                    continue
                placed.append((x, y, len(w["text"])))
                for i, ch in enumerate(w["text"]):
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
                        grid[int(rows * 0.80)][x0 + i] = ch
                        colours[int(rows * 0.80)][x0 + i] = (255, 180, 220)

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
            if is_tty:
                draw_signature(out)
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
