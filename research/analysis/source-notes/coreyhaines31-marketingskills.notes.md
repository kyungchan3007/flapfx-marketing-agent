# coreyhaines31/marketingskills — analyst note

- Repo: https://github.com/coreyhaines31/marketingskills @ `68882ca594fc09dccb6385118df4b06ded66a26e` (MIT)
- Popularity: 64,060 stars / 9,409 forks, last pushed 2026-12-03. Stars measure popularity. They don't show marketing results.
- Analyzed: all 53 `skills/*/SKILL.md`, AGENTS.md (CLAUDE.md is a symlink to it), `evals/triggers/prompts.json` + README,
  the per-skill `evals/evals.json` format, and the references of the content/SEO/research skills.
- Note: the brief estimated about 59 skills. The commit has **53**.
- Raw stored: 182 files under `datasets/raw/coreyhaines31-marketingskills/` (53 SKILL.md, AGENTS.md, CLAUDE.md, LICENSE,
  trigger prompts + README, 124 reference .md files from 18 content/SEO/research skills). Full list is in SOURCE.md.

## 1. Architecture

- **A flat skill pack with no orchestrator.** Each skill is a folder with `SKILL.md` (<500 lines). It may also have
  `references/` (loaded on demand), `evals/evals.json`, `scripts/` and `assets/`. It installs to `.agents/skills/` across agents and also
  ships as a Claude Code plugin marketplace (`.claude-plugin/marketplace.json`).
- **Routing = frontmatter `description`.** The model picks a skill from the listing.
  - AGENTS.md treats descriptions as a budget. Each one is ≤500 chars and the whole pack is ≤24,000 chars.
  - The reason: Claude Code caps the skill listing at about 30k chars, and skills past the cap show up name-only
    (evals/triggers/README.md, measured 2026-11-09).
  - Before 2.14.3, 26 of 53 skills lost their descriptions this way.
- **Description formula** (AGENTS.md "Description Field Best Practices"), used by every skill:
  1. The user intent ("When the user wants to…").
  2. The judgement questions it answers ("…or asks whether a result is real, can we stop…").
  3. Operative rules that must apply before the body is read (e.g., cold-email: "turn off open tracking"; copywriting:
     "a declined claim names the evidence that would unlock it").
  4. Neighbour skills for scope ("For X, see Y").
  - The repo's finding: descriptions that only say what a skill *makes* lose advice and judgement questions, because the model answers those
    from its own knowledge without loading the skill.
- **Body skeleton.** A role line, then "Before Starting / Initial Assessment" (read the context file, then ask only for what's missing), then
  frameworks, output format, task-specific questions, and Related Skills.
  - Larger skills open with a **Reference Routing** table that maps user questions to reference files (ai-seo, cro, emails, ads).
- **Tools layer** (not analyzed in depth): `tools/REGISTRY.md`, about 67 zero-dependency Node CLIs, integration guides and Composio.
  Skills name tools as optional. When a tool is missing, they fall back to WebFetch and mark metrics unavailable rather than estimating
  (competitor-profiling).

## 2. Context sharing (the central pattern)

- `skills/product-marketing/SKILL.md` builds **`.agents/product-marketing.md`**, using the template in its Step 3:
  - 14 sections: product, audience, personas, pains, competitive landscape (direct/secondary/indirect), differentiation,
    objections + anti-persona, JTBD four forces, verbatim customer language, brand voice, proof points, goals,
    optional Paid Ads guardrails, and Learnings.
- How it's built: auto-draft from the codebase (README, landing pages, package.json), then the user corrects it. Or a
  one-section-at-a-time interview.
- **Versioned**:
  - Each substantive change bumps `Document version` and adds a newest-first changelog line that says what changed and why.
  - Typo-only fixes don't bump the version.
  - A repositioning is flagged as such, because downstream skills will now generate against it.
- **Learnings table** (product-marketing "Maintaining Learnings"):
  - Columns: Date | Learning | Evidence (test, n, duration) | Applies to | Status (active/watch/retired).
  - What earns a row: a test that reached its planned sample, a pattern seen in 2+ campaigns, a decision with a reason, or a correction given twice.
  - Retire entries rather than delete them, so nobody re-tests a settled question. Keep about 20 active entries.
  - Any skill can *propose* a row. A row is added only after user approval.
  - copywriting, emails, ads and ad-creative read it before drafting and won't re-propose angles that were already tested.
- **All 53 skills include the same preamble.** It reads the context file (with fallbacks `.claude/product-marketing.md` and the legacy
  `product-marketing-context.md`) and asks only for missing info. marketing-plan instead tells the agent to run product-marketing first.
- Secondary context files:
  - `.agents/brand.md` / `.agents/design.md` for visual brand (ad-creative, image, social, sales-enablement, video).
  - `.agents/loops/` for loop state, and `.agents/seo/` for SEO operator memory.
- AGENTS.md also recommends a Claude-Code-only option: inject the file at the top of a skill with
  `` !`cat .agents/product-marketing.md` ``. It's kept out of cross-agent SKILL.md files on purpose.
- `references/brand-voice.md`:
  - Build the voice from evidence (copy that performed, then founder writing, then sales/support, then reviews, then copy you'd never write).
  - Write 3–5 attributes, each with *means / doesn't mean / real line*.
  - Blind-test it against competitor copy.
  - If top-performing copy keeps breaking the profile, the profile is wrong: log it in Learnings.

## 3. Skill-to-skill routing

- Every description names its neighbours, and every body ends with Related Skills. Explicit hand-offs in the content chain:
  - content-strategy → copywriting ("for the writing itself") → copy-editing ("use after your draft").
  - content-strategy → social (atomization) / launch (ORB) / link-building / ai-seo / programmatic-seo.
  - seo-audit → ai-seo / schema / programmatic-seo / site-architecture / link-building.
  - link-building → seo-audit (rankings-push) when the page itself, not authority, is the problem.
  - competitor-profiling (snapshot) vs reverse-engineer-marketing (history) vs competitors (public pages) vs sales-enablement (battle cards).
    The descriptions disambiguate these explicitly.
- The most cross-linked hubs, by count of outbound skill references: reverse-engineer-marketing (18), events (15), link-building (11),
  competitor-profiling (11), marketing-council (11), content-strategy (10).
- Orchestrators:
  - **marketing-loops** chains skills on a cadence.
  - **marketing-plan** maps skills to AARRR stages and cross-references the 139-idea library in marketing-ideas.

## 4. Notable prompt-engineering techniques (with files)

1. **Information-gain gate** (content-strategy "When Writing Searchable Content"): read the current top results and write one sentence on
   what yours adds (original data, a real example, a tool, a clearer answer, a stronger opinion). If you can't write that sentence, don't
   write the piece.
2. **Input diagnosis bounds the edit** (copywriting "Diagnose the Situation First"; also copy-editing):
   - A: blank or slop. The model has latitude on the angle, never on facts.
   - B: a real voice is present. Restore it and keep the author's vocabulary.
   - C: point edit. Change only what was asked.
   - The diagnosis is stated in one line, with evidence, before writing. "Read taste out of the input": vocabulary, emphasis and omissions
     are the author's choices.
3. **Decompose-and-lock + three-question gate** (copywriting "Drafting Protocol"):
   - Write 2–3 candidates per unit.
   - Test every line: can the reader picture it, can it be proven true or false, could a competitor say it (the swap test).
   - Fewer than 2 passes means rewrite the line or flag it `[NEED: ...]`.
   - Also "ration the punch" and the "leave-it-alone test". This is adapted from Profound's MIT skill.
4. **Claims with an unlock path**: when a claim isn't supported, name it, give the closest supportable alternative, and say what evidence
   would unlock it (copywriting "Claims Must Be Supportable").
5. **AI-tells blacklist + self-check** (copywriting/references/ai-tells.md):
   - 13 structural patterns, each tagged ban or cap: contrast reveals, negation lists, trailing pile-ons, colon reveals, em dashes in short
     copy, reflexive threes, and others.
   - Covers second-generation tells (wisdom-shaped sentences, tidy closers) and "build a writer".
   - A six-step self-check.
   - The rule is reused in copy-editing, social, emails, cold-email and ad-creative.
6. **Seven sweeps with loop-backs** (copy-editing): clarity, voice, so-what, prove-it, specificity, emotion, zero-risk. After each sweep,
   re-check the earlier ones. Optionally finish with a multi-persona **expert panel** that must reach all ≥7 and an average ≥8.
7. **SERP coverage grid for refresh** (copy-editing/references/content-refresh.md):
   - Compare your post against the top 3 results plus 2 others.
   - Classify each gap: expected (4–5 competitors cover it), common (2–3), distinctive (1), uncovered (0).
   - Ignore competitors' word counts.
   - Mark sections Keep / Revise / New and wait for approval.
   - Keep the URL, ranking anchors and voice.
8. **Evidence labeling for research** (competitor-profiling, competitors, reverse-engineer-marketing):
   - Observed / Inferred / Implication (or Not found).
   - "Not observed ≠ absent."
   - Date every fact. Never state a competitor's motive.
   - One scrape can't support "hasn't changed."
   - Persist raw data to dated folders and never overwrite earlier dates.
   - Code does the arithmetic (teardown script).
9. **Research guardrails** (customer-research): confidence label on every insight, a 12-month recency weight, per-source sample bias,
   and no personas from fewer than 5 independent data points. Proxy personas are tagged as provisional.
10. **Anti-hallucination labels in analytics-type work**: ads labels unavailable inputs `MISSING` instead of estimating. ai-seo reports
    AI-answer presence as a rate with n ("cited 3/5") because outputs are non-deterministic. Stats inside skills carry source and date with
    "re-check before quoting" caveats.
11. **Prompt-injection guard**: fetched pages, reviews and creator posts are labelled untrusted data (seo-audit, customer-research,
    competitor-profiling, aso, directory-submissions, influencer-marketing).
12. **Loops as engineered systems** (marketing-loops):
    - Nine-part anatomy: cadence, act-when, purpose, skills, body, self-check, state/idempotency, stop, output.
    - Cadence follows signal speed: rankings weekly, content decay monthly, mentions daily.
    - "When NOT to loop."
    - A banned hype vocabulary.
13. **Two-tier autonomy** (marketing-loops/references/loop-guardrails.md):
    - Read, analyze, draft and stage are autonomous.
    - Spend, send, publish, delete and settings changes are gated unless explicitly authorized with caps and an allowlist.
    - An always-escalate list and a kill switch.
14. **SEO operator shared memory** (marketing-loops/references/seo-operator.md):
    - `.agents/seo/brief.md`, `claims.md` (claims ledger with sources), `queries.csv` (one page ↔ one primary query), `queue.md`
      (ranked by expected conversions per hour of effort), `prompts.md` (AI prompt panel), `snapshots/` and `reports/`.
    - Run schedule: per run / weekly / monthly.
    - Default ship mode is "open a PR for review."
15. **Schema honesty** (schema): being valid schema.org doesn't make markup eligible for a Google feature. FAQ, HowTo and sitelinks
    search box rich results are retired, so don't implement markup to chase them. In seo-audit: web_fetch can't see JS-injected JSON-LD,
    so don't report "no schema" from it.

## 5. Workflow for the content chain (as the repo implies it)

1. **product-marketing**: build or update `.agents/product-marketing.md` (ICP, voice, customer language, proof).
2. **customer-research / competitor-profiling**: VOC quotes, themes and dated competitor facts. These feed the context file.
3. **content-strategy**:
   - Pillars and clusters, buyer-stage keywords, idea sources.
   - Weighted scoring: impact 40 / fit 30 / search 20 / resources 10.
   - Calendar split 60/30/10.
   - Information-gain gate per piece.
   - 10 titles per post and about 5 edit passes.
4. **copywriting**: draft. Note this is page-focused; there is no long-form blog drafting skill.
5. **copy-editing**: seven sweeps, AI-tell check, expert panel for high-stakes copy.
6. **seo-audit / schema / ai-seo**: on-page checks, BlogPosting schema, extractable blocks, freshness.
7. **social**: atomize the flagship piece. **link-building / directory-submissions**: authority.
8. **analytics / marketing-loops**: measure. Content-decay and rankings-push loops trigger refreshes (copy-editing content-refresh).
   Results go back into Learnings.

## 6. Evals

- **Per-skill**: `skills/*/evals/evals.json`, 488 cases in total.
  - Each case has a `prompt`, an `expected_output` narrative and an `assertions` list (e.g., content-strategy #1: "Checks for
    product-marketing.md", "Uses prioritization scoring framework").
  - These are behavioural assertions for an LLM grader. No runner for them was found in this scope.
- **Trigger routing**: `evals/triggers/prompts.json` has 171 prompts: direct / indirect / near-miss per skill, plus 12 with no marketing
  task.
  - Held-out sets (heldout..heldout4) test advice and judgement phrasing.
  - `scripts/trigger-eval.mjs` runs headless `claude -p` with only the Skill tool and scores the first skill invoked.
  - It also runs a crowded condition (+90 other skills) and reports noise (80–88% on identical runs).
  - Method: tune on one set, judge on an unread set.
- Results are self-reported (Sonnet, 2026-11-09, 98.7–100% on prompts.json; 92.5% on crowded heldout4 judgement prompts).
  **Claimed, unverified.** They measure skill selection, not marketing outcomes.

## 7. Claims to treat carefully (claimed, unverified)

- copywriting: clearer copy "+81% conversions, 38% shorter sales cycle…" (cited from a book).
- ai-seo:
  - Princeton GEO-bench gains (+41% quotations, +31% stats, keyword stuffing −8%).
  - BrightEdge AIO coverage, Ahrefs CTR drop, Profound citation shares.
  - These are dated and caveated in the skill, but they are sample-specific research or vendor data.
- content-strategy: link-earning multipliers (stat roundups 4.25x). The skill itself labels this as a single vendor study.
- directory-submissions: "2.8× higher AI citation rates" for a clean heading hierarchy (no inline source).
- Commercial bias:
  - README sponsor blocks (e.g., Omnia).
  - Magister is the maintainer's own product. seo-audit requires disclosing that when recommending it.
  - Partner tools appear throughout the tools registry.

## 8. Reusable for Flapfx

- **The shared context file plus Learnings**: one versioned `product-marketing.md`-style doc for flapfx.com that every agent step reads
  first, with user-approved, evidence-backed learnings and a changelog. This is the strongest pattern.
- **Description-as-routing-contract** (intent + judgement questions + operative rule + neighbours) if Flapfx is built as skills, plus a
  trigger-eval harness with held-out prompts.
- **Content QA stack**:
  - Information-gain gate.
  - Three-question gate and `[NEED: ...]` flags.
  - AI-tells blacklist + self-check.
  - Seven sweeps with an expert-panel threshold.
  - Claims-with-unlock.
  - These can become automated checks on blog drafts.
- **Content refresh procedure**: SERP coverage grid, keep/revise/new outline, approval gate, and keeping the URL and anchors.
- **Research evidence policy**: Observed/Inferred/Not found, dated facts, no motive claims, dated raw-data folders, confidence labels,
  minimum sample sizes.
- **SEO operator memory layout** (claims ledger, query map with one page per query, ranked queue, AI prompt panel, snapshots, weekly report)
  and loop guardrails (draft and stage autonomously; publish only with approval; kill switch). This fits the later SEO and analytics phases.
- **ai-seo audit method**: index check per engine, a prompt panel by awareness stage, repeated runs with mention rates.

## 9. Not reusable as-is (and why)

- **No blog-writing skill**: copywriting targets landing, pricing and homepage copy. Flapfx needs its own long-form flow:
  brief → outline → draft → edit → SEO pass → publish. This pack only supplies the QA layers around it.
- **SaaS/B2B framing** throughout: ICP, MRR, demos, battle cards. Flapfx's audience and model would need re-framing.
  Unverified what Flapfx sells; check with the lead.
- **Most skills are irrelevant for phase 1**: paid ads, CRO, signup, paywalls, SMS, revops, prospecting, cold email, pricing and offers.
  29 records are categorized "Other".
- **Time-sensitive facts** (2026 Google feature retirements, AI crawler names, vendor stats) go stale and need a refresh mechanism.
- **No CMS publishing or approval workflow** for content. Only the SEO operator's "open a PR" and the general guardrails.
- **Tool coupling**: keyword data depends on paid MCPs (Ahrefs, Semrush, DataForSEO). Vendor and partner recommendations should be filtered.
- **English-only examples**. seo-audit's international section helps if Flapfx is multilingual. Unverified whether it is.
