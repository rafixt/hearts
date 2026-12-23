# Termux Hearts 💗

Glowing heart animations that run live inside Termux.
Pure Python — nothing to install.

## Files

| File | What it does |
|---|---|
| `neon_heart.py` | A 3D-style neon heart: outline traced, rings unfold, it swings and beats, sparks fly, and a quote appears word by word |
| `love_you_heart.py` | "I love you" in many languages and scripts flies in, settles into a heart, and the heart slowly turns with glitter |
| `heartbreak.py` | A heart of dots cracks and falls apart |
| `love_languages.py` | A heart filled with love words from many languages |
| `love_letter.py` | An envelope opens and love words fly out |
| `lifeline.py` | An ECG line under a beating heart |
| `heart_infinity.py` | Scarlet heart with woven infinity light |
| `two_of_us.py` | A tiny love story in four scenes |
| `heart_30_languages.py` | Beating heart with I love you in 30 languages |

## Install (once)

```bash
pkg update
pkg upgrade -y
pkg install git python
git clone https://github.com/rafixt/hearts.git
cd hearts
```

## How to run

```bash
python neon_heart.py
python heart_30_languages.py
python two_of_us.py
python heart_infinity.py
python lifeline.py
python love_letter.py
python love_languages.py
python heartbreak.py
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
