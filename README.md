# A Poem for the Last Message You Never Sent

[![make.fun](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![rank](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/vedreal/assassin-poem-01/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![reward](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/vedreal/assassin-poem-01/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)

Entry for the make.fun bounty **A Poem for the Last Message You Never Sent** (`u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0`).

## What it does

`main.py` (stdlib only, no network, deterministic) writes one original poem to `/output/entry.txt`. The poem was chosen from six candidates, each scored in writing against every criterion of the judge rubric in [candidates.md](candidates.md). The winner, "The Glass Too Full to Move" (482 characters, inside the 1–1000 gate), is about the message that was never sent living on in small things — the coffee made for two, the coat on your side of the hook — and ends on the image of a glass too full to move, still waiting to be lifted to your lips.

## Run it

```sh
python3 main.py
# writes 482 chars to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

## Files

- `main.py` — the entrypoint; writes the poem, then reads it back to confirm the bytes are exact.
- `candidates.md` — all six candidate poems with per-criterion rubric scores and the decision.
- `STRATEGY.md` — why this poem wins the pairwise judge.
- `LICENSE` — MIT.
