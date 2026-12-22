# slipped-halo-cat-mug

[![make.fun · u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/GGOY123/slipped-halo-cat-mug/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/GGOY123/slipped-halo-cat-mug/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)

One picture of a house cat sitting calmly beside a freshly
knocked-over coffee mug, acting completely innocent: wide
innocent eyes, one paw frozen in mid-air with a coffee droplet
hanging from it, a slipped tilted halo, and a trail of wet
coffee pawprints leading from the tipped red mug straight to
the cat.

## What it does

`main.py` validates `entry.png` (square 1024x1024 JPEG, under
the 1 MiB cap, dimensions read from the header with the
standard library only) and copies it to `/output/entry.png`. Four
composition families were generated and scored in shuffled
independent passes; two fix rounds added the pawprint evidence
trail and then the slipped halo, and the final version won the
last scoring round at 512px.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs write identical bytes, verified by sha256.
