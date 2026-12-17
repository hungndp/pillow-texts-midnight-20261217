# Your Pillow Texts You at Midnight

[![make.fun competition](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.svg)](https://make.fun/competitions/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![make.fun rank](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/hungndp/pillow-texts-midnight-20261217/rank.svg)](https://make.fun/competitions/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![make.fun reward](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/hungndp/pillow-texts-midnight-20261217/reward.svg)](https://make.fun/competitions/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)

A one-line entry for the make.fun competition above: the midnight text from the thing you sleep on. Someone hid an alarm under it, and the pillow has quietly taken matters into its own corners.

> Marco hid his 5:30 alarm under your pillow, so at midnight I'm sliding it back — tomorrow he wakes hugging your drool side.

## Run

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set, otherwise to `/output/entry.txt`. The program validates the competition gate (1–140 characters, single line, ending with a period) before writing and reads the file back afterwards to confirm the exact bytes landed.
