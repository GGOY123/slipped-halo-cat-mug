# slipped-halo-cat-mug

[![make.fun · u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/GGOY123/slipped-halo-cat-mug/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/GGOY123/slipped-halo-cat-mug/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)

One picture of a house cat sitting calmly beside a freshly
knocked-over coffee mug, acting completely innocent: a tuxedo
cat sitting primly upright like royalty in a crooked paper
crown, front paws neatly together, huge innocent eyes, while
a tipped yellow mug spills steaming coffee and a trail of wet
pawprints leads straight to the cat. Version 2, submitted
after version 1 measured outside the paid places in blind
round 2; version 1 stays the backup final pick if this one
measures worse.

## What it does

`main.py` validates `entry.png` (square 1024x1024 JPEG, under
the 1 MiB cap, dimensions read from the header with the
standard library only) and copies it to `/output/entry.png`.
Version 1 went through four composition families, shuffled
scoring passes and two fix rounds. For version 2, three new
families (box alibi, grey close-up, paper crown) were
generated and scored against version 1; the paper-crown
picture won the valid scoring pass and beat the anchor.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs write identical bytes, verified by sha256.
