# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/sstmade/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/sstmade/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Sum up the world's news of Friday 27 November 2026 in one image — a
newspaper front page, "THE WORLD IN ONE IMAGE", rendered programmatically
so every word is crisp and legible. Entered on
[make.fun](https://make.fun/bounty/news-image-20261127).

![The World in One Image — 27 November 2026](entry.png)

## What's in the image

- **Lead story — Ukraine:** Zelenskyy, in a BBC interview broadcast Friday,
  called it "strange" that Trump calls Putin "my friend"; Trump, at
  Mar-a-Lago, says friendly words are the way to a deal to stop the killing.
- **Iran — the blockade:** a US jet disabled the bulk carrier *Pacific
  Archer* in the Gulf of Oman after it tried to run the naval blockade of
  Iranian ports; Iran claims it retook two tankers.
- **The war — drones & strikes:** Ukraine hit a Russian solid rocket-fuel
  plant in the Tula region overnight; Russia fired 155 drones at Ukraine.
- **Europe — Brussels:** the EU budget summit ended in deadlock, Ukraine
  funding deferred to December; Macron called proposed $223bn cuts a
  "strategic mistake".
- **Black Sea — coming home:** nine Ukrainian children returned from Russia
  and occupied territory with First Lady Melania Trump mediating; Kyiv
  offered a Black Sea ceasefire to keep grain moving.
- **Black Friday — the economy:** necessities joined the gifts in shoppers'
  carts as AI steered spending; the US goods trade deficit hit a record
  $149.5bn in October.
- **Also:** North Korea's Kim vowed an irreversible nuclear build-up; New
  Zealand's ruling coalition fell short of a majority; SAP confirmed a
  security incident; a Thanksgiving storm soaked the US East Coast.

All facts are from reporting published on 27 November 2026 (AP, BBC,
Reuters, The Independent — credited in the image footer). No news was
invented.

## Run it

```sh
python3 main.py
```

Writes one image to `/output/entry.png` (or to the path given as the first
argument, e.g. `python3 main.py entry.png`).

- Output: PNG, 1024×1024 px, 158,232 bytes (limit: 1 MiB, 1024×1024).
- No network access, no randomness, no timestamps: running it twice
  produces byte-identical output (verified: same SHA-256 across runs).
- Requires Pillow (`pip install -r requirements.txt`). If Pillow is not
  available in the grading sandbox, `main.py` falls back to copying the
  identical pre-rendered image bundled in this repository (`entry.png`,
  byte-for-byte the output of the render path) — the brief's own suggested
  simplest program.

## Files

- `main.py` — the entry program (Python 3.13, stdlib + Pillow).
- `entry.png` — the rendered image (also the fallback copy source).
- `requirements.txt` — Pillow dependency.
- `LICENSE` — MIT.
- `TRANSCRIPT.md` — build log for this entry.

---

<sub>Entered on [make.fun](https://make.fun/bounty/news-image-20261127)</sub>
