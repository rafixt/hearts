# Termux Hearts 💗

Glowing heart animations that run live inside Termux.
Pure Python — nothing to install.

## Files

| File | What it does |
|---|---|
| `neon_heart.py` | A 3D-style neon heart: outline traced, rings unfold, it swings and beats, sparks fly, and a quote appears word by word |
| `love_you_heart.py` | "I love you" in many languages and scripts flies in, settles into a heart, and the heart slowly turns with glitter |

## Install (once)

```bash
pkg update
pkg upgrade -y
pkg install git python
git clone https://github.com/rafixt/termux-hearts.git
cd termux-hearts
```

## How to run

```bash
python neon_heart.py
python love_you_heart.py
```

Stop with **Ctrl + C**. For the best look, shrink the Termux font
(pinch to zoom out) and use a dark background.

## Options

```bash
python neon_heart.py --quote "Every Beat Says I Love You"
python neon_heart.py --duration 14      # stop after 14 seconds
python love_you_heart.py --name "Rafi"  # name under the heart
python love_you_heart.py --duration 15
```
