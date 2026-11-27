# 27 November 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/ahmed1813544/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/ahmed1813544/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

A newspaper front page drawn in code that sums up Friday 27 November 2026
in one image. `main.py` (Python 3 standard library only, no network, no
file reads) draws the 1024×1024 PNG deterministically and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.png`.

## The six stories

1. **Parade postponed — New York, USA.** Macy's 100th Thanksgiving Day
   Parade was moved to Saturday, the first postponement in its 100-year
   history, as a nor'easter battered the US East Coast and left about
   900,000 homes and businesses without power.
   *(The Times; The Wall Street Journal)*
2. **New mass strike feared — Ukraine.** President Zelenskyy warned that
   Russia is completing preparations for a new mass strike on Ukraine's
   energy and logistics infrastructure; crews raced to restore power in
   six regions after overnight missile and drone attacks.
   *(Reuters; Kyiv Post)*
3. **Black Friday record — USA.** Adobe forecast a record $12.9 billion
   in US online spending on Black Friday, up 9.2% on 2025, and the
   National Retail Federation expected 126 million Americans to shop.
   *(Adobe Analytics; National Retail Federation)*
4. **Bangkok blast — Thailand.** An explosion and fire at the Bangchak
   oil refinery in Bangkok injured 9 people, 3 of them critically;
   nearby residents were evacuated and all production was halted.
   *(CNN / AP; Al Jazeera)*
5. **Cairo tanker fire — Egypt.** A fuel tanker overturned and burst
   into flames on the Ring Road in Cairo, killing 31 people and injuring
   21; the driver was detained.
   *(Associated Press; Al Jazeera)*
6. **UK migration plunges — United Kingdom.** Net migration fell to
   77,000 in the year to June 2026, the lowest since 1997 outside the
   pandemic and about 90% down from the 2023 peak.
   *(Office for National Statistics)*

Also in the footer: EU leaders split over a €45 billion loan to Ukraine,
and the Pittsburgh Steelers released quarterback Aaron Rodgers.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs write byte-identical `entry.png` files.

## License

MIT — see [LICENSE](LICENSE).
