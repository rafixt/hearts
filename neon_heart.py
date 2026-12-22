#!/usr/bin/env python3
"""
Neon Heart - Termux edition.

A glowing 3D-style neon heart drawn with dots in the terminal: the
outline is traced, rings unfold inside it, the heart swings and beats,
sparks fly, and a quote fades in.

    python neon_heart.py
    python neon_heart.py --quote "Every Beat Says I Love You"

No packages needed - pure Python. Stop with Ctrl + C.

"""

import argparse
import math
import random
import shutil
import sys
import time

QUOTE = "Every Beat Says I Love You"
FPS = 24
DURATION = 0           # 0 = loop forever

STOPS = [(255, 50, 150), (255, 90, 210), (170, 90, 255), (70, 200, 255)]

def gradient(p):
    p = max(0.0, min(0.999, p)) * (len(STOPS) - 1)
    i = int(p)
    f = p - i
    a, b = STOPS[i], STOPS[i + 1]
    return tuple(int(a[k] + (b[k] - a[k]) * f) for k in range(3))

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
    ap = argparse.ArgumentParser(description="Neon heart in Termux")
    ap.add_argument("--quote", default=QUOTE)
    ap.add_argument("--fps", type=float, default=FPS)
    ap.add_argument("--duration", type=float, default=DURATION,
                    help="stop after this many seconds (0 = loop)")
    ap.add_argument("--frames", type=int, default=0,
                    help="show only this many frames (for testing)")
    args = ap.parse_args()

    term = shutil.get_terminal_size((80, 24))
    cols, rows = term.columns, term.lines
    rng = random.Random(11)
    stars = [(rng.random(), rng.random(), rng.random()) for _ in range(90)]
    sparks = [(rng.random() * math.tau, rng.uniform(0.7, 1.3),
               rng.random()) for _ in range(70)]

    out = sys.stdout.buffer
    is_tty = sys.stdout.isatty()
    frame_no = 0
    try:
        if is_tty:
            out.write(b"\033[?1049h\033[?25l")
        start = time.monotonic()
        while True:
            t = time.monotonic() - start
            cycle = t % 14.0
            grid = [[" "] * cols for _ in range(rows)]
            colours = [[None] * cols for _ in range(rows)]

            def put(x, y, ch, colour):
                ix, iy = int(round(x)), int(round(y))
                if 0 <= ix < cols and 0 <= iy < rows:
                    grid[iy][ix] = ch
                    colours[iy][ix] = colour

            for sx, sy, tw in stars:
                if math.sin(t * 2 + tw * 9) > -0.2:
                    put(sx * cols, sy * rows, ".", (90, 90, 140))

            cx, cy = cols / 2, rows / 2
            scale = min(cols * 0.42, rows * 0.95)
            beat = 1 + 0.07 * max(0.0, math.sin(t * 4.2)) ** 3
            swing = math.sin(t * 0.9) * 0.18
            trace = min(1.0, cycle / 3.2)
            unfold = max(0.0, min(1.0, (cycle - 2.4) / 3.8))

            # Inner rings, unfolding like a 3D wireframe.
            for ring in range(1, 9):
                depth = ring / 9 * unfold
                if depth <= 0:
                    continue
                shrink = 1 - depth * 0.55
                for i in range(140):
                    tt = i / 140 * math.tau
                    hx, hy = heart_point(tt)
                    x = cx + hx * scale * shrink * beat + swing * depth * 6
                    y = cy + hy * scale * 0.52 * shrink * beat
                    put(x, y, "·", gradient(depth))

            # Main outline, traced at the start of each cycle.
            steps = int(220 * trace)
            for i in range(steps):
                tt = i / 220 * math.tau
                hx, hy = heart_point(tt)
                put(cx + hx * scale * beat, cy + hy * scale * 0.52 * beat,
                    "●", gradient(i / 220))

            # Sparks around the heart.
            if cycle > 4:
                for ang, speed, phase in sparks:
                    life = ((t * speed + phase) % 1.6) / 1.6
                    hx, hy = heart_point(ang)
                    r = 1 + life * 0.35
                    put(cx + hx * scale * r, cy + hy * scale * 0.52 * r,
                        "✦" if life < 0.5 else "·",
                        gradient(phase))

            # Quote, word by word.
            if cycle > 7.5:
                words = args.quote.split()
                shown = words[:int((cycle - 7.5) / 0.45) + 1]
                text = " ".join(shown)
                fade = min(1.0, (cycle - 7.5) / 1.5)
                colour = tuple(int(c * fade) for c in (255, 180, 220))
                x0 = int(cx - len(text) / 2)
                for i, ch in enumerate(text):
                    put(x0 + i, int(rows * 0.80), ch, colour)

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
