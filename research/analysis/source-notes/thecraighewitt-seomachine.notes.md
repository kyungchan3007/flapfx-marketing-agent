# thecraighewitt-seomachine — analyst note

Repo: https://github.com/TheCraigHewitt/seomachine @ 120e7b46 (MIT, 7.6k stars, pushed 2026-10-23). Raw: datasets/raw/thecraighewitt-seomachine (48 files).

## Architecture
- Claude Code workspace. `CLAUDE.md` defines a command-agent model: 24 slash commands in `.claude/commands/` orchestrate; 11 agents in `.claude/agents/` act as specialist reviewers; 26 skills (names match coreyhaines31/marketingskills, content differs — likely an earlier fork, unverified).
- Python layer (`data_sources/modules/`, not copied) does intent classification, keyword density, SERP length comparison, Flesch, 0-100 SEO score, a 5-dimension content scorer, Unicode scrubber, WordPress publisher.
- Folder pipeline: topics/ -> research/ -> drafts/ -> review-required/ -> published/; rewrites/, repurposed/.
- Brand truth lives in `context/*.md` (brand-voice, style-guide, seo-guidelines, target-keywords, internal-links-map, features, competitor-analysis, writing-examples), pulled into commands by @-include.

## Notable techniques (file refs)
- `commands/write.md`: rigid article skeleton — direct answer in first 1-2 sentences, one of 5 hook types, Agree/Promise/Preview intro, Key Takeaways box written after drafting, 4-7 H2, 2-3 named mini-stories, 2-3 contextual CTAs, checklists (SEO, AI-search, engagement).
- `commands/write.md` "Automatic Quality Loop": score -> if <70 apply top 3-5 fixes -> rescore -> max 2 iterations -> route to `review-required/` with `_REVIEW_NOTES.md`. Clear, cheap, deterministic gate.
- `commands/rewrite.md`: explicit change-scope tiers (light / moderate / major / overhaul) before editing.
- `commands/performance-review.md` + `agents/performance.md`: opportunity classes (positions 11-20 quick wins, decliners, low CTR, trending, competitor gaps) with impact 50/effort 30/confidence 20.
- `commands/research-ai-citations.md`: 100+ prompt set, manual sampling of AI answers, brand/competitor/source logging, on-page vs off-page action split.
- `commands/publish-draft.md`: WordPress post created as `draft` only — human publishes.
- `agents/editor.md`: robotic red flags vs human green flags list; sentence/paragraph metrics.

## Conflicts with official guidance (see google-* notes)
- Fixed 2000+ words and 1-2% keyword density: Google says no word-count target and no density; stuffing is spam.
- "Mini-stories" with fictional named people presented as scenarios: risks fabricated experience (helpful-content who/how; QRG trust). If used, must be labelled hypothetical.
- `/scrub` states its purpose is making AI text look human-written. Google asks for disclosure of automation where readers would expect it; Flapfx already discloses an AI team on /about. Keep only the invisible-character hygiene.
- Mandatory YouTube embed and fixed CTA counts are opinion; uplift stats in prompts (121%, 22x) are unsourced — claimed, unverified.

## Reusable for Flapfx
- Pipeline shape with explicit folders and a human-review escape hatch.
- Deterministic scorer + bounded revise loop (thresholds to be re-derived for Korean text).
- Context-file pattern (brand, features, internal link map, target keywords).
- GSC-driven priority queue and rewrite scope tiers.
- CMS publish as draft only.

## Not reusable / why
- English readability (Flesch) and English AI-phrase lists — Flapfx is Korean.
- DataForSEO dependency (paid) — optional.
- Castos/podcast-specific prompt remnants.
