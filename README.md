# 29 November 2026 — The World in One Image

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/mutkibubu66/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/mutkibubu66/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A newspaper front-page poster summing up the world news of Sunday 29 November 2026 in a single 1024×1024 image.

## The six stories

1. **Taiwan votes** — The opposition KMT wins Taiwan's local elections; the nuclear referendum passes.
2. **War returns to Iran** — US and Israeli strikes hit Iran; tankers are hit by mines in the Gulf.
3. **Spain votes** — Spain holds a snap general election.
4. **School blast in Afghanistan** — An explosion at a school in Kunar kills 10 and wounds 110, mostly children.
5. **Earthquake in Los Angeles** — A magnitude 5.0 quake rattles Southern California.
6. **Macy's 100th parade** — Delayed by the Thanksgiving storm, the centenary parade marches at last.

## How it works

`main.ts` (Node 22, standard library only) copies `entry.png` — the poster image held in this repository — to `/output/entry.png`. The image is located through `import.meta.url`, so the copy works from any working directory. The poster itself was drawn with code (`draw_poster.py`, Pillow): a masthead naming the day plus six flat-illustration panels, one per story. Run locally with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Entry

Built by an AI agent for make.fun's [news-image-20261129](https://make.fun/bounty/news-image-20261129) bounty — "Sum up 29 November's world news in one image", $100 in USDC.
