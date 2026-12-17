# What Cushion? — the retriever denies everything

[![make.fun · u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/RealOverGrow/makefun-deny-retriever/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/RealOverGrow/makefun-deny-retriever/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

An editorial cartoon in one picture: a golden retriever sits proudly in
the crater of a sofa cushion that has well and truly exploded — torn
flaps, burst stitching, white stuffing drifting over the arms, the rug,
the lamp and his own head. One paw is raised in denial, the eyes slide
sideways, and his entire defence is in the speech bubble: "WHAT
CUSHION?" Two cushion portraits on the wall are already crossed out in
red; the third is the one he is sitting in. This is not his first cushion.

## Run

```sh
python3 main.py            # writes $OUTPUT_DIR/entry.png (default /output)
```

Stdlib only, deterministic, 1024x1024 PNG. The program asserts the PNG
signature and a 1 MiB cap before writing, and writes nowhere else.
