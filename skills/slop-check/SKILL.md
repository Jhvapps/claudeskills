---
name: slop-check
description: "Slop score for a page, site, HTML deck or copy: Jack's own work before it ships, or work someone handed him. Score, top 3 fixes, verdict."
---

# Slop check

One verdict on how "AI slop" a piece of work looks, built on the vendored impeccable detector (offline, 62 rules) plus a quick look and a copy read. Two jobs:

- **Jack's own work** (before /ship or any deploy of a page, site or HTML deck): run it, stop the ship on any blocker, then offer `/impeccable polish <target>` for the rest. Fixing a site's front end still needs Jack to name it.
- **Outside work** (agency, freelancer, staff): run it, print the verdict, write the vault note. Never edit their files.

Keep it cheap: no subagents, and do not load impeccable's critique playbooks unless Jack asks for the full critique (`/impeccable critique <target>`).

## Safety (vetted 2026-11-25: vault `50 Stack/Impeccable vet 2026-11-25.md`)

- Engine: `~/.claude/skills/impeccable/scripts/impeccable`, pinned 0.1.30 next to the skill. Prefix every call with `IMPECCABLE_NO_TELEMETRY=1 IMPECCABLE_LIVE_COPY_AGENT=off` (also set in settings.json).
- Never run `impeccable login`, `live` or `generate`, `npx impeccable install`, or turn on the design hook.
- Run from a scratch dir so no `.impeccable/` folder lands in a repo.

## 1. Detector (free, about 5 seconds)

```bash
E=~/.claude/skills/impeccable/scripts/impeccable; D=$(mktemp -d); cd "$D"
export IMPECCABLE_NO_TELEMETRY=1 IMPECCABLE_LIVE_COPY_AGENT=off
"$E" detect --json <url-or-path> > d.json; echo "exit=$?"     # 2 = findings, 0 = clean, 1 = could not scan
"$E" shot <url-or-html-file> --viewport 1280x800,390x844 --out "$D/shots"
python3 -I -c "import json,sys,collections as c; f=json.load(open(sys.argv[1])); print(c.Counter((x['category'],x['severity']) for x in f)); [print(x['severity'],x['category'],x['antipattern'],x.get('snippet','')[:100]) for x in f]" d.json
```

- Works on URLs, local HTML/CSS/JSX/TSX/Vue/Svelte, and HTML decks (Marp).
- Exit 1 with "Navigation timeout" (busy sites never go network-quiet, e.g. WordPress with trackers): open the page in a throwaway headless Chrome and scan it as shown. Never scan a saved HTML file instead (no stylesheets, false hits).
  ```bash
  P=$(mktemp -d); "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --remote-debugging-port=9333 --user-data-dir="$P" --no-first-run --window-size=1280,800 <url> >/dev/null 2>&1 & C=$!
  # wait until http://127.0.0.1:9333/json/list shows the page title, then a few seconds more
  "$E" detect --json --cdp 9333 > d.json; kill $C; rm -rf "$P"
  ```
- Any other exit 1: say "could not scan" and do not score the detector part.
- PDF, PPTX, Docs or pasted copy: no detector. Score on the look and the copy only, and say "detector n/a".

## 2. Look and read

- View both screenshots. Ask: could this be any brand's AI-built site (stock hero, template sections, no real photos, no point of view)?
- Count copy tells (checklist below) in the visible text. For a URL, save the HTML and run `python3 -I ~/.claude/skills/slop-check/copytells.py page.html`: it counts em-dashes, stock words, "not X, but Y", emoji and short full-stop headings, and lists the headings. Judge the rest by reading.

## 3. Score (start at 10, floor 0, round to a whole number)

| Signal | Points |
|---|---|
| Each distinct `slop` rule at `warning` | -1 (max -5) |
| Each distinct `quality` rule at `warning` | -0.5 (max -2) |
| Advisories (either category) | free, mention only if striking |
| The look: made for this brand 0, some template feel -1, generic -2, could be any AI site -3 | 0 to -3 |
| Copy tells: checklist items present, each counted once. 0-2 none, 3-5 -1, 6+ -2 | 0 to -2 |

**Blockers (P0):** `broken-image`, `script-error`, `text-overflow`, `text-occlusion`, `content-hidden-at-rest`, `first-viewport-column-overflow`, or body text contrast under 3:1 (placeholders do not count). A blocker stops Jack's own ship and caps any verdict at FIX FIRST.

**Bands:** 8-10 ACCEPT · 5-7 FIX FIRST · 0-4 SEND BACK.

## 4. Output (one screen, nothing else)

```
SLOP SCORE 6/10 · FIX FIRST
1. <issue in plain English> → ask them to <specific fix>
2. ...
3. ...
Evidence: 11 detector hits (1 slop, 3 quality, 7 advisory), 0 blockers, look -1, copy tells 2
```

Plain words, no rule ids in the three lines, no em-dashes. Worst issue first.

## 5. Vault note (every run)

- File: `10 Businesses/<Business>/Slop check <site> <YYYY-MM-DD>.md` with the verdict block, the detector counts, the URL and the date. Link it from today's daily note.
- Coal & Co venues (Castle Inn, Bull, Berwick, Tollgate, Tea Room, Farm Shop, Taste of Dreams): note goes in `~/repos/coalandco-vault`; Jack's daily note gets one plain line, "Worked on Coal & Co: slop check <site>".

## Copy checklist (one tell per hit)

1. Em-dashes anywhere.
2. "Not X, but Y" or "It's not just X, it's Y".
3. Threes everywhere ("faster, smarter, better").
4. Stock words: elevate, seamless, unlock, empower, leverage, revolutionise, game-changer, cutting-edge, robust, delve, tapestry, journey, supercharge.
5. Promises with no number or proof ("drive growth", "transform your business").
6. Every heading a clipped fragment with a full stop ("Built for growth.").
7. Emoji or sparkle bullets.
8. Round, unsourced stats ("save 40% of your time").
9. Every sentence the same length.
10. A small label chip above every heading (count only when the detector did not run; it already scores this).
