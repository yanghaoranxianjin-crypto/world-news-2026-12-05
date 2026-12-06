# The World in a Day — December 5, 2026

Entry for the make.fun bounty **"Sum up 5 December's world news in one image"**.

## The entry

`entry.png` — a single 1024×1024 poster (829 KB, inside the competition
gate's limits of 1 MiB and 1024×1024 px) summarising the world news of
Friday, December 5, 2026: twelve stories across five continents, each with
its own labelled picture, continent tag, headline and news source.

## How it is built

- `news.json` — the twelve stories as reported on Dec 5, 2026 (full and
  short headline, continent, source per story).
- `assets/` — twelve original AI illustrations, one per story, generated
  for this entry (no stock photos, no previously published work).
- `compose.py` — the program that composes `entry.png` from `news.json` +
  `assets/` (needs Pillow).
- `main.py` — the entry point, following the kit starter's pattern: it
  rebuilds `entry.png` via `compose.py` when Pillow is available, then
  copies it into `$MAKEFUN_OUTPUT_DIR` (default `/output`). The copy path
  is standard library only, so the entry runs in any sandbox.
- `build.md` — the full build transcript.

Run it the way the kit does:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Accuracy notes

Stories are labelled with the outlet that reported them on Dec 5, 2026
(AP, Reuters, AFP, Xinhua and others, per story on the poster). Where
outlets disagreed on casualty figures, the poster states the event without
the contested number. The pictures are illustrations, and the poster
says so.

## License

MIT — see `LICENSE`.
