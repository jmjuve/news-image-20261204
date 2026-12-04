# The World Today — Friday 4 December 2026

[![Rank](https://make.fun/badge/news-image-20261204/jmjuve/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/jmjuve/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

Sum up 4 December's world news in one image — a single front page,
"The World Today", carrying the day's five biggest stories.

## The stories

1. **Rubio: Putin not serious about ending Ukraine war** — the US
   Secretary of State tells NATO allies in Brussels; talks resume
   Friday as Kushner and Witkoff meet European security advisers.
2. **Kim in Beijing** — North Korea's leader arrives by armoured train
   for a first state visit to China; Xi pledges steadfast support.
3. **UAE quits Sudan talks** — the Emirates withdraw from the Quad
   mediating Sudan's war.
4. **Strongest El Niño ever** — the UN says the strongest El Niño on
   record is set to peak in December–January.
5. **A machine proves Riemann?** — an AI-assisted proof of the Riemann
   Hypothesis; the Clay Institute weighs the $1M prize for an AI.

## How it works

`main.py` copies the pre-rendered front page (`entry.png`, 720×960,
under the 1 MiB limit) byte-for-byte to `/output/entry.png`. It
verifies the PNG signature and the size limit first, uses no network,
and is fully deterministic — two runs produce byte-identical output.

```sh
python3 main.py
# wrote /output/entry.png (947823 bytes, sha256 477147d7...)
```

## Competition

[Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204)
on [make.fun](https://make.fun) — $100 USDC, 50 places.
