# alirezarezvani/claude-skills: marketing domain analyst note

- Repo: https://github.com/alirezarezvani/claude-skills @ 40b19f35dbeb989f87fae219f700cbc7af635a61 (MIT)
- Popularity: 30,838 stars, 4,237 forks, last pushed 2026-12-03. That is popularity only. No marketing outcomes are evidenced (see the last section).
- Collected 2026-12-03. Read-only: no scripts were executed. Python helpers were read as source.
- Scope analyzed: 80 artifacts (59 skills, 9 agent/persona prompts, 11 commands, 1 hook config).
- Raw copies: 219 .md files + LICENSE + SOURCE.md in `datasets/raw/alirezarezvani-claude-skills/`.

## 1. Layout and mirror pattern

- Canonical marketing source: `marketing-skill/skills/<skill>/` (51 folders). The plugin docs (`marketing-skill/CLAUDE.md`, `marketing-skills/SKILL.md`) still say "44 skills" and "59 scripts", which is stale.
  - Each skill folder holds `SKILL.md`, `references/*.md` (loaded on demand), `scripts/*.py` (stdlib), and sometimes `templates/`, `assets/` or `evals/evals.json`.
- Sibling plugins:
  - `marketing-skill/video-content-strategist/`
  - `marketing/linkedin/`: 6 skills, 2 agents, 8 commands, 17 scripts
  - `marketing/landing/`: HTML+GSAP landing pages
- Agents: `agents/marketing/` (cs-content-creator, cs-demand-gen-specialist, cs-aeo, cs-webinar-marketer). Personas: `agents/personas/content-strategist.md` and `growth-marketer.md`.
- Commands: `commands/seo-auditor.md`, `commands/cs-aeo.md`, `commands/cs-webinar.md`.
- Mirrors: `.codex/skills/*`, `.gemini/skills/*`, `.hermes/skills/claude-skills/marketing-skill/*` and `.vibe/skills/claude-skills/marketing-skill/*` are symlinks to the canonical folders. For example, `.gemini/skills/ab-test-setup -> ../../marketing-skill/skills/ab-test-setup`. Only the canonical copies were analyzed.
- Hook: `marketing-skill/hooks/hooks.json` registers `skill_router.py` on UserPromptSubmit.
  - It regex-matches the prompt against `skill_routes.json` and injects one line naming a skill.
  - Limits: one hint per plugin per prompt, each skill hinted at most once per session. It never blocks and fails open.
  - Its docstring says it exists because trigger evals found in-scope skills that never fired, and two rounds of description rewrites did not fix that.

## 2. Prompt architecture (repeated across almost every SKILL.md)

1. **Frontmatter description = trigger + tool.**
   - Example: "Use when deciding what content to create ... Maps topic clusters with topic_cluster_mapper.py".
   - Each description names the bundled script so the model runs it before using judgment (`content-strategy/SKILL.md`).
2. **Role line**: "You are an expert X. Your goal is ...".
3. **Before Starting**:
   - If `.claude/product-marketing-context.md` exists, read it first and ask only for what is missing.
   - "Ask in one shot, don't drip" (`content-production`).
   - Push back on vague topics.
4. **Modes**: usually 3, run in sequence or entered directly.
   - research/brief -> draft -> optimize (`content-production`)
   - detect -> humanize -> voice (`content-humanizer`)
5. **Framework body**: tables, checklists, before/after examples.
6. **Proactive Triggers**: problems to flag without being asked.
   - Examples: thin-content risk, keyword cannibalization, intent mismatch, missing sources, CTA/goal disconnect (`content-production`).
7. **Output Artifacts table**: request -> deliverable.
8. **Communication standard**:
   - bottom line first
   - What + Why + How
   - actions have owners and deadlines
   - confidence tags (verified/medium/assumed)
   - specific fixes, not vague advice ("Paragraph 3 averages 32 words/sentence; split it")
9. **Related Skills with WHEN / WHEN NOT**: for example `seo-audit/SKILL.md`. The router matrix in `marketing-ops` has an explicit "NOT this" column.
10. **Progressive disclosure**: a "More in this skill" block says to load references only when needed. `marketing-skill/CLAUDE.md` says to load ONE skill and never bulk-load.

Agents (`agents/marketing/cs-content-creator.md`):
- frontmatter with `model` and `tools`
- Purpose and lane boundaries ("vs content-strategy", "vs cs-aeo")
- a **Hard rule** ("no draft is done until quality gates pass")
- **Step 0**: `cat .claude/product-marketing-context.md`
- Skill Integration: relative paths to scripts, references and templates
- numbered Workflows, each ending in a **Verification** step
- Success Metrics

`cs-aeo.md` adds a scripted **Voice** section: canned lines for refusing fake credentials, refusing pure-AI content, and similar cases.

## 3. Shared context mechanism (most reusable piece)

- `marketing-context/SKILL.md` writes the single canonical file `.claude/product-marketing-context.md`.
- Three modes: auto-draft from repo/site, guided interview one section at a time, update existing.
- 14 sections: product overview, target audience, personas (user/champion/decision maker/financial buyer), pains, competitive landscape (direct/secondary/indirect), differentiation, objections and anti-personas, JTBD four forces, **verbatim customer language** (words to use and to avoid, glossary), brand voice (tone, style, 3-5 adjectives, do/don't), style guide, proof points, content & SEO context (keywords by cluster, internal-link map, 3-5 writing examples), goals.
- `scripts/context_validator.py` scores completeness 0-100. Below 70, the skill sends you back to the interview, because "sibling skills will silently degrade".
- A proactive trigger flags context older than 6 months.
- The LinkedIn plugin does not use this file. It has its own positioning brief plus a `.linkedin-ledger.json` reuse ledger.

## 4. Blog workflow (canonical chain)

From the `marketing-ops` "Content Campaign" sequence and the cs-content-creator workflow:

```
marketing-context -> content-strategy -> (seo-audit) -> content-production [brief -> draft -> optimize]
  -> content-humanizer (before optimization pass) -> (aeo) -> schema-markup -> source-audit (pre-publish)
  -> social-content / email-sequence (distribution) -> campaign-analytics
```

- **content-strategy**:
  - Classify each topic: searchable (volume + buyer intent), shareable (has a distribution hook), both (searchable structure with a shareable angle), or neither (don't write it).
  - `topic_cluster_mapper.py` clusters lexically. Cluster boundaries are then checked by intent manually.
  - Outputs: 3-5 pillars, a priority topic table with keyword and buyer stage, and a cluster map.
- **content-production Mode 1**:
  - Analyze the top 5-10 ranking pages, map their angles, find the gap.
  - Infer intent from a SERP-pattern table (how-to dominance = informational; forum results = discovery/opinion).
  - Gather 3-5 citable sources. Rule: "if you can't cite a specific number, don't make a vague claim".
  - Fill `templates/content-brief-template.md`: keyword, volume, KD, intent, SERP features, reader, objection, angle, why-trust-us, competitive gap, H2 outline, claims to prove, links.
  - The model is told to "identify top ranking pieces", but there is no SERP tool.
- **Mode 2 (draft)**:
  - Outline first: keyword H1, 4-7 H2s.
  - Intro in 3-4 sentences: problem, what this piece does, optional trust reason. Banned opener: "In today's digital landscape".
  - Each H2: point in the first sentence, proof, one takeaway.
  - Conclusion: summary, one next step, CTA.
- **Mode 3 (optimize)**, in fixed order, script first and then manual checks:
  1. SEO: title tag
  2. readability: target 70+
  3. brand voice
  4. structure audit
  5. 2-4 internal links
  6. meta/OG/canonical
  7. quality gates

## 5. Validation rules and scripts (read, not run)

| Script | What it actually checks |
|---|---|
| `content-production/scripts/content_quality_gates.py` | 8 regex gates: heading hierarchy (no skipped levels); paragraphs of 150 words or fewer; image alt text; any stat (%, $, 1,000, 3x) on a line without `[source...]` or `(http...)` fails; H1 50-60 chars; frontmatter description 150-160; at most 1 self-promo phrase ("our product", "sign up", "try free"...); freshness date marker. Verdict PUBLISH / TARGET (at most 2 gates failing with 1 finding each) / BLOCK |
| `content_scorer.py` | 4 x 25 points. Readability: Flesch tiers + sentence-length std-dev. SEO: keyword in title 7, in first 100 words 5, density 0.5-2.5% 5, 3+ H2s 5, title 30-65 chars 3. Structure: intro 30-200 words, 4+ H2s, conclusion cue words, avg paragraph of 80 words or fewer. Engagement: question marks, numbers, example phrases, list items. Grade A+/A/B/C/D |
| `seo_optimizer.py` | title 50-60, meta 150-160, density 1-3%, length 300-2,500, naive "LSI" = frequent non-stopwords |
| `brand_voice_analyzer.py` | fixed word lists for formality/tone/perspective, Flesch, sentence stats. **Does not read the context file**: "compare against brand profile" is left to the model |
| `content-humanizer/scripts/humanizer_scorer.py` | AI-vocabulary list, sentence variance, passive voice, hedging phrases, em-dash rate, paragraph variety -> 0-100 (85+ human, under 30 full rewrite) |
| `seo-audit/scripts/seo_health_scorer.py` | weighted 7 categories (technical 22, content 23, on-page 20, schema 10, performance 10, AI readiness 10, images 5), pass/warn/fail = 1/0.5/0, industry weight shifts |
| `aeo/scripts/aeo_audit.py` | regex counts for E-E-A-T signals (first-person "we tested", dated "in 2026", credentials, `[n]` citations, links, JSON-LD, contact/policy words) + structure; composite vs industry threshold (SaaS 70, healthcare/finance/legal 85) |
| `source-audit` | LLM procedure, not a scorer. `extract_claims.py` pulls links with paragraph context. Every source must be fetched, never judged from memory or snippets. Verdicts: supported / partial / contradicted / not-found / unreachable / opinion, each with a quote. Ships `evals/evals.json` |
| `linkedin-content/post_linter.py` | blocking on the 3,000-char cap, engagement bait, Unicode pseudo-bold; also checks the 140-char fold |
| `linkedin-analytics/pattern_miner.py` | 5 posts on each side, 15% median difference, beat 90% of 2,000 seeded shuffles, multiple-comparisons accounting |

**Doc/code drift (important if reused):**
- `content-production/SKILL.md` and `agents/marketing/cs-content-creator.md` say the gate script enforces keyword 3-5x, readability of 70+, word count within 10%, intro cliché and working links. `content_quality_gates.py` implements none of these.
- The "readability >= 70" threshold actually applies to content_scorer's 4-part composite, not to readability alone.
- Keyword density targets disagree: 0.5-2.5% in content_scorer, 1-3% in seo_optimizer, and "3-5x" in SKILL.md.
- SKILL.md says the title tag and H1 should differ. The gate checks only H1 length.

## 6. Brand-voice and content-quality checks

- **Voice source**: the Brand Voice + Customer Language + Writing Examples sections of the context file. Without it, ask for **one** example and extract its traits: sentence length, formality, humor, stance, signature phrases (`content-humanizer` Mode 3).
- **AI-tell taxonomy** (`content-humanizer/SKILL.md`, `references/ai-tells-checklist.md`), 7 categories with severity:
  1. filler vocabulary (delve, landscape, leverage, robust...)
  2. hedging chains
  3. em-dash overuse
  4. identical paragraph structure
  5. vagueness ("studies show")
  6. false authority
  7. recap conclusions
- Rules for fixing tells:
  - Replace, don't just delete.
  - Never invent specifics. If data is missing, say so or use first-hand experience.
  - The checklist carries a "Last validated: 2026-06" line and an instruction to revalidate every ~6 months.
- **copy-editing**:
  - Seven sequential sweeps: clarity, voice, so-what, prove-it, specificity, emotion, zero-risk.
  - Run an AI detector first. If the score is high, humanize before polishing ("polishing AI mush produces polished AI mush").
- **brand-guidelines**: a tone matrix (voice attribute x context) and an 8-point audit. Copy reviews must check voice attributes, not just grammar.
- **Evidence discipline** across skills:
  - "no fabricated numbers, clients, results, quotes, even as placeholders" (`linkedin-content`)
  - "No fabricated signals" (`cs-aeo`)
  - every claim sourced or labeled as opinion (`content-production` gates)

## 7. Approval / governance

- `ai-decision-authority/SKILL.md` asks three questions in order: is it reversible, who sees it, how often does it happen.
  - **Zone 1 (AI-primary)**: drafts, internal research. The agent acts, with logging and sample audits.
  - **Zone 2 (collaborative)**: anything external. The agent drafts, a human approves, and the agent never holds the send permission.
  - **Zone 3 (human-primary)**: legal, crisis, pricing announcements.
  - Govern the *boundary*: drafting runs free, the send is gated.
  - Always state the misclassification cost.
- LinkedIn plugin:
  - `linkedin_policy_gate.py` returns ALLOW/CONSTRAIN/REFUSE before drafting.
  - Nothing is ever auto-sent.
  - "The author reads every line before it ships."
- There is no CMS or publishing integration anywhere in scope.

## 8. Reusable for Flapfx

1. **Context file + validator.** Make a `flapfx-marketing-context.md` with the 14-section template, a completeness score and a staleness date.
   - For a forex/trading-adjacent brand, add a compliance/risk-disclaimer section. AEO treats finance as YMYL with an 85 threshold, and the cs-aeo hard rules require disclaimers.
2. **Searchable vs shareable decision rule**, plus a brief template filled before any draft.
3. **Mode-based writer** (brief -> draft -> optimize) with the intro, section and conclusion micro-rules and the proactive triggers (cannibalization, intent mismatch, thin content, missing sources).
4. **Deterministic pre-publish gates** with a PUBLISH/TARGET/BLOCK verdict. Reimplement them so the docs and code match, and add Korean/multilingual readability if needed, because Flesch is English-only.
5. **source-audit as a mandatory pre-publish step**: per-claim quoted verdicts. This matters for financial claims.
6. **content-humanizer taxonomy** with a revalidation date. Use voice extraction from one example when the context file is missing.
7. **ai-decision-authority zones** for blog publishing: the agent drafts, a human approves publishing (Zone 2), and the send boundary is gated.
8. **Later phases**:
   - seo-audit health-score categories (incl. AI readiness)
   - the aeo robots.txt AI-crawler pre-flight and extractable block patterns (`aeo/references/extractable_content_patterns.md`)
   - site-architecture hub-and-spoke rules
   - schema Article+Breadcrumb+Person
   - social-content repurposing table plus the linkedin reuse ledger (to avoid reposting the same idea)
   - linkedin-analytics statistical honesty (medians, permutation null, "nothing survived" as a valid result) applied to GSC/blog metrics
9. **Agent structure**: Step 0 context read, hard rules, workflows that end in verification, explicit lane boundaries.

## 9. Not reusable / caveats

- B2B SaaS framing throughout (ICP, MQL/SQL, CAC benchmarks, PLG). Skip the CRO, paid-ads, pricing, ASO, local-SEO, webinar, cold-email and landing-HTML skills for the blog phase.
- Heuristic scorers: regex E-E-A-T, lexical clustering, word-list "brand voice". Useful as lint, not as quality judgment, and none of them understand Korean or other non-English text.
- No keyword or SERP data source. "Analyze top 10 results" assumes web access or user-supplied data. Flapfx needs a real data integration (GSC/Ahrefs etc.) to do this honestly.
- Doc/code drift in the content gates (section 5). Copying the prompts verbatim would make the agent claim checks that never run.
- Benchmarks embedded in skills (CAC ranges, engagement rates) and persona outcome claims have no sources.

## 10. Popularity vs proven results

- Stars and forks show adoption of the library, not marketing effectiveness.
- The repo's `VERIFIED.md` only measures trigger reliability: 22 marketing skills loaded on 2-3 plain-language test prompts and stayed quiet on 1 negative prompt. That is a skill-activation metric.
- Claimed, unverified:
  - content-strategist persona: "100K+ monthly organic visitors", "20%+ MoM growth"
  - cs-aeo: "73% cross-LLM citation correlation"
  - marketing-ops: "every skill works 3x better with context"
- ai-decision-authority self-labels its 70% figure as one observational deployment.
- No controlled marketing-results evidence was found in scope.
