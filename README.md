# Termux Hearts 💗

Glowing heart animations that run live inside Termux.
Pure Python — nothing to install.

> Termux adaptations inspired by the 3D heart and Love-you-heart projects in
> [Biswajit Sahoo's (@neutron.py) Py-animation](https://github.com/Biswajit-sahoo-code/Py-animation).
> The original idea and credit belong to the original author.

## Files

| File | What it does |
|---|---|
| `neon_heart.py` | A 3D-style neon heart: outline traced, rings unfold, it swings and beats, sparks fly, and a quote appears word by word |
| `love_you_heart.py` | "I love you" in many languages and scripts flies in, settles into a heart, and the heart slowly turns with glitter |

## Install

Nothing to install. You only need Python, which Termux already has
(if not: `pkg install python`).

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

## Differences from the originals

- The originals run on PC (pygame window / MP4 render).
- These versions draw with coloured dots and characters directly in
  the Termux terminal, in a loop.

## Credits

- Original projects: [Py-animation](https://github.com/Biswajit-sahoo-code/Py-animation) by Biswajit Sahoo (@neutron.py)
- Termux versions rewritten in pure Python.
