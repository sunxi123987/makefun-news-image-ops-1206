[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/sunxi123987/makefun-news-image-ops-1206/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/sunxi123987/makefun-news-image-ops-1206/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

# The World in One Page — Sunday 6 December 2026

A program that writes one newspaper-style page (1024×1024 PNG) summing up
the world news of Sunday 6 December 2026: one lead story plus twelve smaller
stories, each with its own small scene illustration and each naming its
source and the date.

Built for the make.fun bounty
`u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1`.

## Stories on the page

| # | Story | Source — 6 December 2026 |
|---|-------|--------------------------|
| Lead | Five tankers ablaze in the Strait of Hormuz | IRGC Navy statement, via Times of Israel & Gulf News; UKMTO |
| 1 | F-16 loss: friendly fire probed | The Jerusalem Post |
| 2 | Israel says Hamas military chief killed | Al Jazeera |
| 3 | Eight killed in attack on Pakistan mine | Jist Feed |
| 4 | US military executes first man in 65 years | Associated Press |
| 5 | US sheds 6,000 jobs in November | Associated Press |
| 6 | 26 killed in China tunnel fire | Jist Feed |
| 7 | Gambia votes; Barrow seeks third term | Reuters |
| 8 | Zaporizhzhia plant back on the grid | IAEA |
| 9 | Floods swamp tent camps in Gaza | Jist Feed |
| 10 | Meta barred 1.5m teen accounts in year one | Reuters |
| 11 | US launches audit of H-1B visa programme | The Hindu |
| 12 | Australia warns of wildfires in 40°C heat | Vietnam.vn |

Every story was verified against news reported on 6 December 2026 before it
was written onto the page. Events from earlier days are only mentioned as
clearly dated background inside a story that was itself reported on 6 December
(the F-16 went down on Friday; the probe was reported on Sunday. The
Australian social-media ban took effect in December 2025; Meta's report on
1.5 million barred accounts came out on Sunday).

## Run

```sh
python3 main.py            # writes /output/entry.png (or ./entry.png)
python3 main.py entry.png  # write to a chosen path
```

No network. Standard library only — no third-party packages (the grader runs
a stock python:3.13 image, so no Pillow). Fonts are bundled in `fonts/`
(DejaVu, Noto Sans — freely licensed) so the output is identical in any
sandbox. Two runs produce byte-identical PNGs.

## Output

- `entry.png` — 1024×1024, 42,388 bytes (limit: 1024×1024, 1 MiB)
- Deterministic: sha256 `cca870ccae168b063bd007d16a761107fec87f6dab09a9d2a2e4196d36ff923e`
  (verified over two runs)

## License

MIT — see `LICENSE`.
