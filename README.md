# News Image — 3 December 2026

One image summing up 3 December 2026's world news, for the
`news-image-20261203` make.fun bounty ("Sum up 3 December's world news
in one image").

## What the image shows

A navy header with the date "3 DECEMBER 2026", then four rows — one
story each, a big number on a coloured block plus a short bold
headline:

1. **4** — Houthi missile intercepted over Riyadh, debris hits tower.
   A Saudi-led coalition destroyed a Houthi cruise missile aimed at
   Riyadh; debris fell on an office tower in the Olaya district and
   4 people were hurt. Source: Reuters, via Straits Times /
   Jerusalem Post / The Print.
2. **44 yrs** — Kim heads home after first state visit to China in
   44 years. Kim Jong Un left Tianjin by special train after the
   first North Korean state visit to China since 1982; he met Xi
   Jinping during the visit. Source: Yonhap, via Free Malaysia Today /
   Arirang.
3. **10:00** — Nvidia's Huang testifies to Senate today. Jensen
   Huang testifies in public before the Senate Banking Committee at
   10:00 ET, the sole witness, on US export controls and America's
   AI advantage. Source: Senate Banking Committee hearing notice,
   via Admiral Markets / Morningstar / Longbridge.
4. **850** — India's upper house votes today on 850-seat plan. The
   Rajya Sabha votes on the delimitation package raising the Lok
   Sabha cap from 550 to 850 seats. Source: The Hindu / Times Now /
   Scroll.

Every fact and number was verified against its original source on
3 December 2026 (see `~/workspace/makefun/newsimage03-research.md`).
Nothing in the image goes beyond those verified facts: the missile
story is written as an interception with debris hitting a tower, the
Huang story says only that he testifies today, and the India story
says only that the vote is today — no outcomes are claimed.

## How to run locally

```sh
python3 build_image.py   # renders entry.png (1024x768 PNG)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copies entry.png to out/
```

`main.py` is the submission entry point (standard library only): it
copies the pre-built `entry.png` to `MAKEFUN_OUTPUT_DIR`
(default `/output`). The output is deterministic — identical bytes
on every run.
