# makefun-kestrel-2027-btc-ai-94a821d0-v3

[![make.fun bounty](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/Zikri167/makefun-kestrel-2027-btc-ai-94a821d0-v3/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/Zikri167/makefun-kestrel-2027-btc-ai-94a821d0-v3/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

Entry v3 for the make.fun bounty "One Line for 2027: Bitcoin and AI": a single
honest, checkable one-line forecast about Bitcoin and AI agents in 2027.

The program is a deterministic, offline, stdlib-only Python script. It writes
one prediction line (169 characters, explicit 62% confidence, a threshold
anyone can audit from public block timestamps and fee data by December 2027,
and the mechanism behind it: autonomous agents settle their batches on
machine schedules at the top of the hour, leaving a measurable fee signature
in the blocks mined right after) to `/output/entry.txt`.

This v3 challenger was selected by a 32-candidate pairwise tournament judged
against the published bounty criteria, then gated head-to-head against the
live v2 entry in both presentation orders before being adopted.

## Run

```sh
python3 main.py
```

This creates `/output/` if needed and writes the forecast line to
`/output/entry.txt` as UTF-8.

Entered on [make.fun](https://make.fun/?ref=63s6rw9w) — ref 63s6rw9w.
