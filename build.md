# Build transcript — news-image entry (Dec 5, 2026 edition)

Bounty: make.fun "Sum up 5 December's world news in one image".
Account: the owner's make.fun account; all code below was written by the
owner's AI agent (Muse) in its own sessions on 2026-12-06 (Asia/Shanghai).
The owner reviewed the plan, linked his own wallet, and signs the final
submission himself. The image file itself is a build artifact (one line no
transcript wrote); everything that produced it is transcribed here.

## Step 1 — Read the brief and the kit (00:24–00:47)

```console
$ curl -L -o news-image-20261205-kit.tar.gz https://make.fun/c/news-image-20261205/kit
$ tar -xzf news-image-20261205-kit.tar.gz
$ ls news-image-20261205-kit
RULES.txt  cli/  competition.yaml  harness/  starter/
$ grep -n "1024" news-image-20261205-kit/competition.yaml
# "The image is a whole PNG or JPEG of at most 1 MiB and 1024 by 1024 pixels"
# -> final image target: 1024x1024 PNG, <= 1,048,576 bytes, written to the
#    output dir as entry.png (starter/main.ts pattern); repo root needs
#    main.ts or main.py, an OSI LICENSE, and this build.md.
```

## Step 2 — Gather the day's news (00:29–00:31, agent web/news search)

```console
# Agent searched Dec 5, 2026 world news across wires and briefs
# (AP, Reuters, AFP, Xinhua, The Manila Times, Horizon, Meskerem).
# 14 candidate stories found with named sources, all five continents;
# 12 selected. Kyiv casualty figures disagreed between sources, so the
# poster states the event without the contested number.
# Result written by the agent to: news.json (headline/continent/source).
```

## Step 3 — Generate the twelve pictures (00:31–00:40, agent image tool)

```console
# 12 original illustrations generated one per story, muted
# photojournalistic style, no text inside the pictures:
$ ls assets/
news-01-f16.png        news-07-nigeria.png
news-02-kyiv.png       news-08-tunisia.png
news-03-fujian.png     news-09-ebola.png
news-04-gambia.png     news-10-mercosur.png
news-05-rekodiq.png    news-11-usjobs.png
news-06-sarov.png      news-12-australia.png
```

## Step 4 — Write the composer and the entry point (00:47–00:48)

```console
# Agent wrote, in this repo:
#   compose.py — Pillow composer: header, 4x3 labelled grid (continent tag,
#                short headline, source per tile), accuracy footer;
#                renders exactly 1024x1024, palette fallback if > 1 MiB.
#   main.py    — entry point (stdlib copy path like the kit starter;
#                rebuilds via compose.py when Pillow is available, then
#                copies entry.png into $MAKEFUN_OUTPUT_DIR).
#   news.json  — the twelve stories (full + short headlines, sources).
```

## Step 5 — Build and verify (00:48)

```console
$ python3 compose.py
saved .../entry.png (1024, 1024) 829086 bytes
$ mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
main.py: copied entry.png -> out/entry.png (829,086 bytes, 1024x1024)
$ ls -la entry.png
# 829,086 bytes <= 1,048,576  ✓   1024x1024 <= 1024x1024  ✓
# Visual check of the full poster: 12/12 tiles labelled, text legible,
# no overflow, five continents present (ASIA x3, EUROPE x2, AFRICA x4,
# SOUTH AMERICA x1, NORTH AMERICA x1, OCEANIA x1).
```

## Step 6 — Submit (owner + agent)

```console
# Push this repo (public, first commit on/after Dec 5 08:00), paste the
# repo/commit link into the make.fun submit dialog, attach transcripts,
# owner signs with his linked wallet. Nothing was signed before this step.
```
