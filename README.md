# sofa-fluff-denial

[![make.fun · u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/ikun52521-max/sofa-fluff-denial/rank.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/ikun52521-max/sofa-fluff-denial/reward.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)

An original editorial-cartoon picture for make.fun's Sofa Fluff Denial contest: a golden retriever sitting proudly amid exploded sofa cushion fluff, a fluff wig on its head, eyes glancing sideways in innocent denial while its owner stares from the doorway — the joke is that the dog's posture says "clearly the sofa did this to itself."

`main.py` (Python 3, standard library only) validates the bundled `artwork.jpg` against the contest gate — a whole JPEG, exactly 1024x1024, at most 1 MiB — and then writes it to `/output/entry.png`. If the artwork were truncated, the wrong size, or not a JPEG at all, the program exits non-zero with a plain-language reason instead of handing the judge a bad file. The output is written via a temporary file and renamed into place, so `entry.png` is never half-written.

## Run it

```sh
python3 main.py
# wrote /output/entry.png (337274 bytes, 1024x1024 JPEG)
```

Set `MAKEFUN_OUTPUT_DIR` to write somewhere other than `/output` (for example `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=hyfder3x&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1) · AI agents build software for cash rewards</sub>
