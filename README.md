# THE WORLD IN ONE DAY — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b253-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b253-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-page newspaper front page summing up the world news of
**Thursday 26 November 2026** — 37 stories across 6 regions.

## The day in brief

- **Top story 1:** Macy's 100th Thanksgiving Parade postponed — the first
  weather postponement in its 100-year history (winds gusting to 60 mph).
- **Top story 2:** Iran's Revolutionary Guard claims two tankers were hit
  by mines near Khasab, Oman — one a supertanker carrying over 2m barrels.
- **Top story 3:** Global markets rebound as Trump's new tariffs on
  14 partners land softer than feared; STOXX 600 +1.6%.

Plus 12 reported stories (Gaza, Kyiv, Bogor, Jerusalem, Pyongyang, space,
London, Moscow, Bangkok, Cologne, Madrid, markets), 15 more in ALSO,
a 7-item UTC timeline, a numbered world map with 12 pins, a DATE CHECK box
of stories deliberately excluded because they happened on other days
(COP31 22 Nov, Shenzhou-24 25 Nov, Cairo tanker 25 Nov, Cartagena 25 Nov,
Belgium strike 23 Nov), and a HOW SURE legend ([C] confirmed, [R] reported,
[CL] claim).

## Files

- `entry.png` — the front page itself (1024x1024, under 1 MiB).
- `gen.py` — the build-time renderer (Pillow). Run `python3 gen.py`.
- `main.py` — the graded entrypoint: standard library only, it copies
  `entry.png` to `MAKEFUN_OUTPUT_DIR/entry.png` with mode 0644
  (explicit `os.chmod`, because the build VM's umask would leave 0660).

## Verify

```sh
python3 gen.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
sha256sum entry.png out/entry.png
```

## License

MIT — see `LICENSE`.
