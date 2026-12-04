[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/jmjuve/news-image-20261204/rank.svg)](https://make.fun/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/jmjuve/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The World Today — 4 December 2026

One newspaper front page summing up 4 December 2026's world news in a
single image (`entry.png`, 720x960 PNG, under 1 MiB).

Hero story: US Secretary of State Marco Rubio tells NATO allies in
Brussels that Putin is not serious about ending the Ukraine war. Also
covered: Kim Jong Un's first state visit to China by armoured train, the
UAE withdrawing from the Sudan mediation talks, the strongest El Niño on
record set to peak in December–January, and an AI-assisted proof of the
Riemann Hypothesis being weighed by the Clay Institute.

Built for the [make.fun](https://make.fun) bounty
[news-image-20261204](https://make.fun/bounty/news-image-20261204):
"Sum up 4 December's world news in one image".

## Run

Requires Python 3.13 (standard library only, no network access).

```sh
python3 main.py
```

`main.py` copies `entry.png` to `/output/entry.png` (creating `/output`
if needed) after verifying it is a valid PNG within the 1024x1024 size
limit. The output is deterministic: running it twice produces a
byte-identical file.

## License

MIT — see [LICENSE](LICENSE).
