# Hawkeye Playoff Report

A scouting report on every team Iowa could meet in the 2026 12-team College Football Playoff: vibe, quarterback, scoring numbers and how each matchup looks from Iowa's side. Companion to The Saturday Slate (`../saturday-slate/`), same type and neutrals, Iowa black-and-gold hero.

Live artifact: https://claude.ai/artifact/9ESuN5hzSNFhxFKPa9b2k2 (private by default; share from the page's Share menu)

## Files

- `fragment.html` is the source of truth: `<title>`, fonts, `<style>`, markup, then one `<script>` holding the data and the render code. This is the file published to the artifact.
- `build.mjs` wraps the fragment in a full document and writes `../hawkeye-playoff-report.html`. Run `node hawkeye-playoff-report/build.mjs` from the repo root.

## Data blocks (top of the `<script>`)

`STYLES` and `FIT` (labels and colors), `IOWA` (profile), `CHECKS` (hunches fact-checked), `TEAMS` (one object per team), `ROAD` (seed scenarios), `CAL` (calendar), `MINIS` (teams just outside), then `ROOT` and `GROUPS` just above the render code.

A `TEAMS` entry: `k, name, mono, tc, ti, rec, cfp, conf, coach, grp (r1|top|rest), style (def|off|bal), path, vibe, known, o/or (points scored, rank), d/dr (points allowed, rank), qb [name, text], off, def, up[], down[], rep (optional reputation check, may hold HTML), iowa {fit (mud|track|hard), text}`.

The style map plots `o` against `d` straight from `TEAMS`, so changing a number moves the dot. Label offsets live in `LAB` inside the chart function.

## First edition (Sat Dec 5, 2026, before Selection Sunday)

Built before the ACC, SEC and Big Ten title games finished, so seeds and opponents are projections. After the bracket is official (Sun Dec 6):

1. Replace the projected seeds and Iowa's first-round opponent: `ROAD`, each team's `path` and `grp`, `cfp` ranks, `rec` after the title games.
2. Remove the "Still open" notice in the hero, the "Saturday's rooting guide" (`ROOT`), the top-bar "before Selection Sunday" text and the "Not final" footer paragraph.
3. Add Iowa's kickoff time and TV once announced (first round is Fri Dec 18 or Sat Dec 19).
4. Re-check any team whose seed or opponent changed, and update results as rounds finish.

## Sourcing rules

Same as the Slate: no invented stats. Scoring numbers come from Sports-Reference, CFBStats, Georgia's and Utah's stat pages, NBC Sports and AP reporting; when sources disagree, mark the number approximate or leave it out. The "Iowa read" boxes and fit labels are editorial and are labeled that way on the page.
