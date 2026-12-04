# verification — news-image-20261203 ("THE DAY OF FIRSTS")

Built 2026-12-04 (16:00 AWST build slot). Summarized day: Thursday
3 December 2026 (UTC). 45 stories (3 leads + 10 small cards + 32
register), 11 regions, 6-figure numbers band, 6-marker UTC timeline,
record-book spine, locator map + USA-east-coast detail inset, DATE CHECK,
footer with every cited source expanded.

## Full exclusion list (DATE CHECK on the page names ≤6; the rest live here)

1. Nepal August-flood toll raised to 5,366 — disaster authority said
   2 Dec (reported in the 3 Dec Early Edition as "yesterday").
2. Edmundo González returns to Venezuela — landed 21:16 local 3 Dec =
   01:16 UTC 4 Dec.
3. Democrat flips Minnesota's 1st House seat (Jake Johnson beats Brad
   Finstad by 317 votes) — AP called 19:26 ET 3 Dec = 00:26 UTC 4 Dec.
4. Senegal migrant boat, >100 dead off Mauritania — first reported
   1–2 Dec.
5. US Supreme Court hears AR-15 ban arguments — oral arguments
   Wednesday 2 Dec.
6. EU ban on AI "nudification" apps takes effect — 2 Dec.
7. Botswana: 41 elephants dead after water-pump failure — government
   statement 1 Dec.
8. Abby Choi murder verdict (Hong Kong) — reported 4 Dec.
9. US Treasury cuts off Pakistan's United Bank Ltd UAE branches —
   announced 2 Dec.
10. Spotify Wrapped 2026 — published 2 Dec.
11. NHL Rangers 10–3 Sharks — 19:00 ET 3 Dec = 00:00 UTC 4 Dec.
12. Kenya begins commercial oil production — commissioned 2 Dec.
13. South Africa mine deaths hit five-year high, 62 killed — Reuters
    reported 2 Dec.
14. Gaza storm flooding night of 1–2 Dec — see P14 (the 3 Dec item is
    the report/funeral; the drowning is flagged "2 Dec" on the page).
15. 2 Dec Kyiv embassy/Opera wave (21 killed) — see P01 (the 3 Dec
    item is the mall wave).
16. Copernicus November >2°C data — published 2 Dec; see P53 (the
    3 Dec item is the WMO El Niño statement). The >2°C figure appears
    nowhere on the page.
17. Brazil Q3 GDP contraction — IBGE release date not firmly verified
    (reported 2–3 Dec); not used.
18. Premier League matchweek 13 + Chess Game 7 — played 2 Dec,
    reported 3 Dec; P07 is in the register with "(2 Dec)" in the line.

Flagged items kept on the page (flag in the line, never hidden):
- P07 Arsenal held 1–1 — "(2 Dec)" in register line 16.
- P09 Hormuz tanker — CLAIM tag + "IRGC says…" in the card summary;
  live-blog timestamp suggests late 2 Dec UTC (noted in news.json).
- P14 Gaza storm — "drowning 2 Dec" in register line 21.
- P25 OpenAI — "(late)" in register line 24 (late-reported WSJ story).
- P33 Nyala strike — "Overnight" in register line 33 (strike
  overnight 2–3 Dec; condemnation reported 3 Dec).
- P49 Fonterra — single source (Europutas feed); register only.
- P57 Black Foils — single source (Afloat); register only.
- P48 Ecuador seizure — single-aggregator source (News Ecuador);
  cited as "Ecuadorian authorities" in pool.md, register only.

## Pin-spacing numeric check (min centre distance ≥ 17 px)

Measured by /tmp/fit.py from the rendered geometry (not by eye):

Main map (8 pins; the 5 US-east-coast pins live in the inset):
- Minimum centre distance 17.7 px — pins 7 (Geneva) / 13 (Oslo).
- Other close pairs: pins 4 (New Delhi) / 8 (Hormuz) 17.9 px;
  pins 8 / 11 (Jerusalem) 18.9 px. All ≥ 17 px. PASS.

Detail inset (USA east coast, pins 3, 6, 9, 10, 12):
- Minimum centre distance 18.0 px — pins 6 / 12.
- All five pins verified on US land (longitude west of the coastline
  at their latitude, checked numerically). PASS.

Why an inset (NEW finding — geometry, not a spec deviation):
DC (-77.04, 38.90) and New York (-74.01, 40.71) are 3.6 px apart on
the 304 px world map, and 17 px is ~20° of longitude at that scale.
Any triangle arrangement of the five pins around the two true spots
puts pins in the wrong state (Kansas, Mexico) or the ocean — the
first render did exactly that (pin 9 in Mexico, pin 6 in Kansas).
The inset plots all five on US land with leader lines to their true
spots; the world map carries one dot at the shared true spot labelled
DETAIL. The spec's "small triangle around the true spot" instruction
is satisfied inside the inset (DC pins form a triangle around the DC
spot; NY pins sit north of the NY spot).

## Text-measurement results (/tmp/fit.py — ALL CHECKS PASSED)

Every display text measured against its column before rendering:
masthead date / subhead / spec strip widths; all 6 numbers-band
figures and labels (≤ 2 lines); all 6 timeline time labels (no
overlap; 02:49/03:18 pair nudged apart with leader lines) and event
labels (no overlap; 03:18 event on a second row); chips row; all 3
lead headlines (≤ 3 lines), summaries (≤ 5 lines), WHY IT MATTERS
(≤ 3 lines), meta lines; all 10 card headlines (≤ 3 lines),
summaries (≤ 2 lines), source lines; all 32 register lines measured
whole (number + chip + headline + source); record-book spine ends
y = 551 ≤ 552; DATE CHECK 3 lines; footer sources 4 lines.

Text-overflow fixes made during the build (fit script caught them):
1. Chips row overflowed at 10 px — main.py falls back to 9 px
   (measured total then fits).
2. Lead P52 meta line overflowed ("CoinDesk · Morningstar / Dow
   Jones") — card now cites "CoinDesk · Morningstar"; Dow Jones
   stays in the footer sources list.
3. Card P19 sources overflowed ("Motley Fool · Morningstar /
   MarketWatch") — card now cites "Motley Fool · Morningstar";
   MarketWatch stays in the footer.
4. Register 37 headline overflowed — shortened to "Mexico opposition
   occupies INE chamber" (INE = National Electoral Institute).
5. Register 38 headline overflowed — shortened to "Ecuador–US seize
   2 tons of drugs, $70m".
6. Record-book spine header "THE RECORD BOOK" measured 97 px at
   9 px bold vs an 88 px spine — set to 8 px; spine record gap
   6 → 4 px so the spine ends in zone (y = 551).
7. Lead vertical budget overflowed by 15 px on first layout — lead
   scene 110 → 96 px, line spacing 3 → 2 px.
8. Bitcoin lead scene: the red down-arrow was an ambiguous
   quadrilateral — redrawn as a shaft + triangular head.
9. Map DC/NY cluster (see pin section above) — rebuilt as a detail
   inset; also re-oriented the DC triangle so no leader line crosses
   a pin face (first inset version had the NY leader ending inside
   pin 9's disc).

Visual checks (render read at 2–3× zoom):
- Timeline strip: 6 exact times, one event per marker, labels clear
  of the header and edges; 02:49/03:18 pair legible.
- Map pins: all 8 world pins on the right landmass; inset pins on
  US land; legend complete (13 entries).
- Register: numbered list in 3 columns, one line per story, tag +
  source on every line; no overflow.
- DATE CHECK: 3 lines, legible at 11 px, red-bordered box.
- Every small-card scene depicts something nameable in one word:
  parliament (S1), podium (S2), hearing room (S3), ocean current +
  thermometer (S4), tanker (S5), signing desk (S6), pardon documents
  + seal (S7), Knesset seats (S8), shield + servers (S9), Nobel
  chair + medal (S10). No abstract colour blocks.

## Region-count note (NEW finding — spec inconsistency)

The build spec's masthead strip says "10 REGIONS" but its own chips
list contains 11 categories (Europe, Middle East, North America,
East Asia, SE Asia, South Asia, Sub-Saharan Africa, North Africa,
Latin America, Oceania, Global), summing to 45. Global counts as a
region (mistakes log correction 48). The page prints the honest
count, "45 STORIES · 11 REGIONS", and the chips sum to 45.

## Source notes

- Short forms used on cards/register and their footer expansions are
  all in news.json `footer_sources`. Every cited source appears in
  the footer.
- SAGIRE and Europutas are kept as reported — no verified fuller
  form exists (mistakes log correction 26); noted here rather than
  invented.
- "Daily Fox" (register) = Daily Fox News (footer); "Wash. Post" =
  Washington Post; "Phil. DND" = Philippine Department of National
  Defense; "Latam Chron." = Latam Chronicle; "Bilkul" = Bilkul
  Online; "Kilambi" = Kilambi News; "Pan Africa" = Pan Africa News
  Media; "Mai TV" = Mai TV Fiji.
- The $132bn cyber market-cap gain is labelled "(est.)" on the card
  (AInvest estimate, per pool.md). The OpenAI $50bn figure is the
  WSJ's report, flagged "(late)". The Papua 62 toll carries
  "confirmed 4 Dec" on the lead. The Hormuz tanker is CLAIM with
  "IRGC says…" attribution. No computed day-counts in any scene.
- No Noto fonts: DejaVuSerif/DejaVuSans only, verified present in
  /usr/share/fonts/truetype/dejavu/ (no DejaVuSans-Oblique on this
  image — the subhead renders upright, per correction 117).

## Sandbox-test results

- Normal render, run twice via `python3 main.py` with
  MAKEFUN_OUTPUT_DIR set: byte-identical, exit 0.
  sha256: 3239b70ea729b0a1198b37d16a57ef301cc836131114b5ffec8e9370c5e1bf1e
  size: 246,647 bytes (≤ 1 MiB), 1024×1024.
- `python3 -S main.py` (no site packages, no Pillow): falls back to
  the bundled entry.png beside the script, exit 0, identical sha256.
- Grader-like: read-only copy of the entry dir, cwd=/, user nobody,
  `python3 -P -s main.py` with MAKEFUN_OUTPUT_DIR set: exit 0,
  identical sha256. The first attempt failed only on the test setup
  (copied files were not world-readable); rerun with correct
  permissions passed.
- render() was also called directly during the build so exceptions
  surface instead of being swallowed by the fallback (correction 118).
- main.py writes to OUTPUT only; no writes beside the script
  (correction 65b). Fonts: DejaVu only, every load falls back to
  ImageFont.load_default() (corrections 65a, 117). PIL import guarded
  with HAVE_PIL (correction 104).
