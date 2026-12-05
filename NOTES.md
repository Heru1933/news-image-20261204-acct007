# NOTES — news-image-20261204

## The image

`entry.png` (1024×1024) is a newspaper front page covering Friday
4 December 2026: 42 stories, 15 of them drawn as illustrated heroes,
27 in brief. Layout: navy masthead, numbers strip, UTC timeline,
hero rows, also-on columns, numbered world map, date-check bar,
confidence legend, sources footer.

## Story set

- 26 stories from the user's hard-news file for 4 December (7 heroes +
  19 also-on).
- 16 stories from fresh research for 4 December (8 heroes + 8 also-on).
- Parts B, C, D of the user file were not used; no other research added.

## Date check

Every story was checked against its original publication date; only
stories first published on 4 December 2026 are in the image.

- Excluded: the Sarov blast — it happened on Thursday 3 December
  evening, so it is not a 4 December story.
- Excluded as unverified in either source file: the Senegal migrant
  boat, the Abby Choi verdict, the Tunisia shipwreck, the Japan student
  killing, and the reference image's other also-on items.
- Bitcoin figures use full-day verified numbers: broke below $50,000
  for the first time since August 2024, evening around $47,450, a flush
  22:45–23:09 UTC to about $42,000, close near $45,358, down about 14%.

## Map

Coastlines are Natural Earth 110m land data, equirectangular
projection, same projection as the pins. Hero pins 1–15 are placed at
their real locations; the Bitcoin pin sits in the open Atlantic off
the US east coast, not on land. Dots 16–42 mark the also-on stories;
the chess story has no known location so it has no dot, and the
SpaceX story (two Falcon 9 launches) has two dots, Florida and
Vandenberg.

## Illustrations

Each hero illustration is drawn for this entry. The Bitcoin hero is a
candlestick downtrend chart ($53k → $42k) with a drawn coin. No
photographs, no faces, no victims, no blood, no real logos.

## Build

`main.py` is a fresh, stdlib-only copy entrypoint written for this
entry: it copies `entry.png` to the grader output directory and exits
0. No font files are committed to this repo.
