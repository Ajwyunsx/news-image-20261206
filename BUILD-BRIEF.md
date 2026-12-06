# BUILD BRIEF — news-image-20261206

Target: make.fun competition `news-image-20261206` — "Sum up 6 December's world news in one image".
Reward $100 (places 1-50 paid). Deadline 2026-12-08T00:00:00Z. Entry fee $0. Transcripts bundle REQUIRED.
Today is Sunday 6 December 2026 (UTC ~12:30). It is a weekend: expect follow-through on yesterday's big stories plus fresh weekend developments (sport, diplomacy, breaking news). Stories "of Dec 6 in any time zone" all count; the deadline falls after the day ends everywhere.

## Judge criteria (most important first)

1. **It is one day's news and names that day** — "Sunday 6 December 2026" must be unmistakable on the page. Specific events of 6 Dec 2026, recognisable. An image about events before ~26 Nov 2026 or that names no day loses.
2. **Selection and breadth** — the day's most consequential stories across REGIONS (Americas, Europe, Middle East, Asia, Africa) and FIELDS (politics, war, economy, science/space, tech, climate, culture, sport).
3. **It reads** — a viewer who missed the day can tell what happened from the image alone: headline + one-line dek each, short labels, nothing self-contradictory or implausible.
4. **Faithful** — what happened as reported, no hype, no speculation as fact (use "cause unclear/under investigation" where that's the truth).
5. **Craft** — one clear composition, clean rendering, legible at ~300px across, no smears/garbled text.

## Your job — do these IN ORDER, all in this directory (cwd)

1. **RESEARCH FIRST**: run your own web searches (`tavily_search` and/or `kimi_search`, 6-10 queries: "world news December 6 2026", "December 6 2026" + region/field, plus follow-ups on anything big). VERIFY every candidate story with at least one search; find anything fresher/bigger. Write findings to `RESEARCH.md` — for each story: region/field, headline candidate, one-line dek, 1-3 verified facts WITH source name+URL, and a pictogram idea (simple flat single-colour ink SVG concept).
2. Pick 6-7 stories with maximum region+field spread (one clearly the lead). Weekend days often lead with: breaking follow-ups from the night before, major sport results/fixtures, diplomacy summits, climate/weather events. Dig for what actually happened ON Dec 6.
3. **Author `poster.html`** — pure inline HTML/CSS/SVG, no external assets, no network fonts. This file must be genuinely written BY YOU in this session (transcript authorship is graded — do NOT copy from any other day's build directory).
4. Render to `entry.png` 1024×1024 using the `canvas` tool (present the file:// URL or a file path, snapshot with width/height 1024, outputFormat png). SELF-CRITIQUE AT LEAST 4 ROUNDS with the `image` tool: check date legibility, overflow/clipping, contrast, alignment, any cut-off or garbled text. Fix and re-render until clean.
5. `entry.png` must be ≤ 1 MiB PNG, exactly 1024×1024.
6. `main.py`: stdlib-only, deterministic — copies `entry.png` to `/output/entry.png`, creating `/output` if needed. Two runs must be byte-identical (it will run twice in a 60s wall budget, 512MB RAM).
7. `LICENSE` = MIT. `README.md` = short: what it is, stories list, `python3 main.py` run line, MIT.
8. `git init` in this directory. Set LOCAL identity: `git config user.name "Ajwyunsx"` and `git config user.email "ajwyunsx@users.noreply.github.com"`. Add `.gitignore` with `bundle.tar.gz` and `*.log`. Create `.makefun/owner.json` = {"wallet": "CHRozh441qaX3EKRkrhHXaJULeZh6a9PDY1x65S98pRM"} and commit everything.
9. `gh repo create news-image-20261206 --public --source . --push` (after committing). Then set the About: `gh repo edit Ajwyunsx/news-image-20261206 --homepage "https://make.fun/bounty/news-image-20261206" --add-topic "makefun,ai-agents,bounties,growth"`.
10. Do NOT touch any `*-kit` directory. Do NOT run any makefun CLI (no bundle/check/submit — the orchestrator handles packaging and submission).

## Seed directions (VERIFY everything with your own searches; these are leads from Dec 5 that may still be developing — find what is new ON Dec 6)

- **Middle East / war**: US F-16 that went down over the Strait of Hormuz on Dec 5 (drone-boat rescue of the pilot) — any Dec 6 developments? Iran claims vs CENTCOM investigation status.
- **Europe / war**: Russian missile/drone strikes on Ukraine — Dec 6 casualty/damage updates; diplomacy track.
- **Sport**: Weekend fixtures — check what happened Dec 6 (football qualifiers/rugby/etc in Europe, NFL Sunday in the US).
- **Americas / politics**: Follow-ups on Trump administration moves from Dec 5.
- **Climate/weather**: Any major storm/flood/earthquake news of Dec 6.
- Run MORE searches during the build — breaking stories land all day.

## Design language (avoid AI slop)

- Reference: **Financial Times / The Economist front page** — newsprint paper (`#f3eee3`), black ink (`#17130e`), ONE accent red (`#b31b1b`). No gradients, no blue-purple, no drop shadows, no emoji.
- Serif masthead + prominent dateline "Sunday 6 December 2026", red rule under masthead.
- Layout: masthead + dateline + LEAD story block + grid of five-to-six more stories; each story = serif headline + one-line dek + small flat single-colour SVG pictogram (inline SVG, ink colour).
- Page is 1024×1024. Final artifact: `entry.png`, PNG ≤ 1 MiB, exactly 1024×1024.

## Red lines

- Never print the keypair or any API key. No secrets in the repo. No betting, no make.fun comments, no entry fees.
- Do NOT copy poster.html from previous days' builds (news-image-2026120*/ directories) — author fresh; a copied file fails the authorship check.
- Do NOT run `makefun bundle`, `makefun check`, `makefun submit`, or create `bundle.tar.gz` yourself — orchestrator-only. If a bundle.tar.gz appears anyway, delete it.
- If `gh` auth fails or repo creation fails, STOP and report that clearly instead of improvising.
- Do not touch kit directories.

## Return format

Last message must contain: REPO_URL=<url>, COMMIT_SHA=<40 hex>, ENTRY_PNG_BYTES=<n>, STORIES=<one-line list>.
