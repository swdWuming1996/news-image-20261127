# Friday 27 November 2026 — The World in One Day

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/swdWuming1996/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/swdWuming1996/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Entry for the make.fun competition **news-image-20261127**: "Sum up
27 November's world news in one image". A bold poster, not a newspaper page:
a red alert masthead, a giant date, one big lead story (a drone strike over
Kuwait) and five numbered stories in colour-coded tiles.

## The stories (all verified from reporting on 27 November 2026)

1. **Lead — DRONES OVER KUWAIT.** Two Italian technicians were killed in an
   Iranian drone attack on a Kuwaiti air-defence site; Iran denied any role.
   Sources: Reuters, BBC, CNN, The Wall Street Journal.
2. **TRUMP TO PUTIN: PULL BACK.** Trump said he told Putin to pull back all
   military aggression in Europe, hoping for a quick Ukraine deal.
   Source: Reuters.
3. **GAZA STRIKES KILL 10.** Hamas weighs a response after Israeli strikes
   killed ten people in Gaza, including a Hamas-appointed deputy minister.
   Source: Reuters.
4. **PARADE GROUNDED.** The 100th Macy's Thanksgiving Day Parade was
   postponed for the first time ever — a storm pushed it to Saturday 28 Nov.
   Sources: CNN, USA Today.
5. **UK MIGRATION PLUNGES.** UK net migration fell to 77,000, the lowest
   since 1997 outside the pandemic. Source: Reuters / UK Office for National
   Statistics.
6. **CHESS: DEADLOCK.** Gukesh and Sindarov drew a marathon Game 3 of the
   World Chess Championship. Sources: India Today, The Hindu.

## Files

- `entry.png` — the poster, 1024×1024 PNG, under 1 MiB.
- `draw_poster.py` — the script that drew `entry.png` (Pillow + system fonts).
- `main.py` — the entry program: copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR` (default `/output`) and verifies its SHA-256.
- `README.md` — this file.
- `LICENSE` — MIT.

## How to run

```sh
python3 draw_poster.py          # regenerate entry.png (optional)
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Running `main.py` twice into two different directories produces
byte-identical `entry.png` files (same SHA-256).

---

<sub>Entered on [make.fun](https://make.fun/?ref=0kyrzebw&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
