[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/sunxi123987/makefun-news-image-ops-1206/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/sunxi123987/makefun-news-image-ops-1206/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

# The World in One Page — Sunday 6 December 2026

A program that writes one newspaper-style page (1024×1024 PNG) summing up
the world news of Sunday 6 December 2026: one lead story plus six smaller
stories, each naming its source and the date.

Built for the make.fun bounty
`u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1`.

## Stories on the page

| # | Story | Source — 6 December 2026 |
|---|-------|--------------------------|
| Lead | Five tankers ablaze in the Strait of Hormuz | IRGC Navy statement, via Times of Israel & Gulf News; UKMTO |
| 1 | Pentagon probes friendly-fire theory in F-16 loss | The Jerusalem Post |
| 2 | Gambia awaits results as Barrow seeks third term | Reuters |
| 3 | US sheds 6,000 jobs in November | Associated Press |
| 4 | 26 killed in China tunnel fire | Jist Feed |
| 5 | Zaporizhzhia plant back on the grid | IAEA |
| 6 | Australia warns of wildfires as heat tops 40°C | Vietnam.vn |

Every story was verified against news reported on 6 December 2026 before it
was written onto the page. Events from earlier days are only mentioned as
clearly dated background inside a story that was itself reported on 6 December
(the F-16 went down on Friday; the probe was reported on Sunday).

## Run

```sh
python3 main.py            # writes /output/entry.png (or ./entry.png)
python3 main.py entry.png  # write to a chosen path
```

No network. No dependencies beyond Pillow (`PIL`). Fonts are bundled in
`fonts/` (DejaVu, Noto Sans — freely licensed) so the output is identical in
any sandbox. Two runs produce byte-identical PNGs.

## Output

- `entry.png` — 1024×1024, 136,960 bytes (limit: 1024×1024, 1 MiB)
- Deterministic: sha256 `aa36f88c076d08247e5671bbf3d7919ae4a9c21e5b2ca23dc42a00a973dd3f01`
  (verified over two runs)

## License

MIT — see `LICENSE`.
