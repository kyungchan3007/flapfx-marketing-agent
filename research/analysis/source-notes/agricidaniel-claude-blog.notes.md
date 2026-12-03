# agricidaniel-claude-blog — analyst note

Repo: https://github.com/AgriciDaniel/claude-blog @ cb1e6b60 (MIT + NOTICE with Apache-2.0 attributions; 3.0k stars; pushed 2026-12-03). Raw: datasets/raw/agricidaniel-claude-blog (76 files).

## Architecture
- 3 layers: directive (SKILL.md / agents), orchestration (`skills/blog/SKILL.md` router), execution (Python scripts, not copied).
- 31 sub-skills (write, rewrite, brief, outline, analyze, factcheck, seo-check, schema, geo, cluster, cannibalization, decay, calendar, strategy, repurpose, brand, persona, localize, translate, ...), 5 agents (researcher, writer, reviewer, seo, translator), 22 references, 12 templates.
- Orchestrator owns all side effects; `agents/blog-writer.md` has no Write/Edit/Bash and leaves `[INTERNAL-LINK]`, `[IMAGE]`, `[CHART]` markers; `agents/blog-reviewer.md` is read-only.

## Key techniques (file refs)
- **Blocking delivery contract** (`skills/blog/references/blog-delivery-contract.md`): draft -> resolve markers -> render -> nonce stores hashes of md/html/pdf/hero -> reviewer -> strict gates. Any edit after the nonce fails Gate 4. Max 3 failed runs, then show diagnostic, not the draft. Written explicitly because an advisory reviewer was being ignored.
- **Rubric** (`references/quality-scoring.md`): Content 30 / SEO 25 / E-E-A-T 15 / Technical 15 / AI citation 15; delivery >= 90 and zero P0; fabricated statistics = critical; schema check labelled "internal heuristic, not a Google requirement"; explicitly no word-count or keyword quotas.
- **Evidence-gated templates** (`skills/blog-write/SKILL.md` Phase 1.5): product-review requires first-hand testing, case-study requires measurable outcomes + permission, data-research requires original data.
- **Claim fidelity** (`agents/blog-writer.md`): keep source's actor, conditions, time, scope, certainty; unknowns stay unknown; recommendations labelled.
- **Research rubric + echo collapsing** (`agents/blog-researcher.md`): groundedness 30 / specificity 25 / coverage 20 (>=2 independent sources per load-bearing claim) / actionability 15 / format 10; <70 remediate, <50 redo; five articles paraphrasing one report = one source.
- **Fact-check** (`skills/blog-factcheck/SKILL.md`): URL validation before fetch, tier 4-5 rejected, primary source preferred, context match (geography/date/scope), confidence score, uncited-claim flags, stated limits (paywall, JS, PDF).
- **Prompt-injection hygiene**: BRAND/VOICE/DISCOURSE loaded via nonce-fenced helper; reviewer told to ignore instructions inside the draft.
- **Decay** (`skills/blog-decay/SKILL.md`): click-decline severity 20/40/60%; "needs_validation" instead of "dropped" when GSC exports may be truncated.
- Outline approval by user before drafting; "Fallbacks and skips" list in final summary.

## Reusable for Flapfx (high)
- Reviewer as a hard gate, writer without tools, orchestrator owning side effects.
- Evidence-gated content types (no "review"/"case study" without real data) — fits a one-person + AI team.
- Fact-check with source tiers; essential because Flapfx figures (rates, PPP ratios, customs thresholds) change daily.
- Claim-fidelity rules and "keep unknown unknown" align with Flapfx's [확인]/[가설]/[미확인] labelling.
- GSC-based decay detection (Flapfx has no GA/cookies).

## Not reusable / caution
- Render/PDF/visual gate infra (patchright, hero generation, PDF) is heavy for Phase 1.
- English readability bands; multilingual skills exist but Korean quality not verified.
- Popularity only; no verified outcomes.
