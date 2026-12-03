# tymoshenko-dmytro/seo-writer-agent: analyst note

- Repo: https://github.com/tymoshenko-dmytro/seo-writer-agent @ 1898c330b46b6d05c831ba1b7d3463f694b74fa8 (MIT)
- Popularity: 1 star, 1 fork, last pushed 2026-11-01. The README says it writes the author's company blog and shows a 52-second demo. Config comments cite internal trial numbers. No ranking or traffic results are published: claimed, unverified.
- Raw copy: AGENTS.md + core/prompts/*.md (10 prompts) + LICENSE. No code copied. Code was read, never executed.
- Analyzed: 11 artifacts (AGENTS.md + 10 prompts). Code read for pipeline facts: core/orchestrator.py, core/agents/{editor,deep_researcher,fix_applier,fix_routing,edit_verifier}.py, core/qa_review.py, core/qa_model.py, core/qa_changes.py (apply_safe/machine_change), core/validators.py, config.yaml.

## Architecture

A self-hosted Docker app made of a Flask "Studio" UI and a `cli.py` that exposes every UI action as a JSON command. A LangGraph pipeline runs the agents, and each agent's prompt lives in `core/prompts/<name>.md`. Prompts are generic. Project specifics enter through five slots filled from texts saved at setup: `{{project_name}}`, `{{audience}}`, `{{brand_voice}}`, `{{product_facts}}`, `{{editorial_rules}}` (an empty slot renders as "None given"). Users can edit prompts in Configure > Prompts, but the `output-contract` block is kept as shipped.

External services: Anthropic (writer, editor), OpenAI (one review read, gpt-image-2 covers), Parallel (deep research), Ahrefs MCP (keywords, SERP, LSI), Scrapfly/Playwright (page audits, screenshots), Winston AI (uniqueness), WordPress REST (publishing).

## Pipeline order (core/orchestrator.py, docs/architecture.md)

init -> keyword (Ahrefs) -> brief -> gate -> deep research (Parallel) -> gate -> write (Opus) -> visual -> finalize -> first version saved -> one review -> safe fixes applied -> rest listed for a person.

- Gate after brief (`after_brief`): no `sections` -> abort before the most expensive call.
- Gate after deep (`_precondition`): an empty research corpus, no primary keyword or an empty keyword pool (when Ahrefs is on) -> abort. In that case `article.md` is deliberately not written. The code comment explains why: an article once shipped APPROVED 91 on an empty corpus.
- finalize writes article.md, the keyword report (06_keywords.md) and the Winston uniqueness report (warn below 90%, fail below 80%, matches shorter than 8 words ignored).

## Research and fact-checking

- Keyword researcher (`keyword_researcher.md`):
  - Uses only the numbers provided, and the primary keyword must appear verbatim in the data.
  - "Winnable over big": weigh page-level referring domains together with DR.
  - The length/format benchmark is measured in code from 3-7 prototype competitor pages (top 10, at least 700 words, at least 2 H2s), and the prompt must not re-estimate it.
- Brief (`brief_generator.md`) writes open research questions that must not presuppose an answer.
- Deep researcher (`deep_researcher.py`):
  - The Parallel "pro" processor answers each question with facts that carry a `source_url` and `as_of`, plus key statistics and explicit `gaps`. "Not found" is never treated as evidence that a product lacks a feature.
  - A top-up does one Search call per named product that has no facts (up to 8).
  - `_evidence()` keeps a fact only if every capitalised word and at least 60% of the claim's content words appear in the cited page excerpt.
- Writer (`copywriter.md`):
  - Changeable third-party claims must come from the researched facts, with an inline link. Research gaps are never stated as fact.
  - Product claims come only from the product facts (the sole authority).
  - Competitor selling pages are never linked; the claim is attributed in prose instead.
- Code checks (`validators.py`): uncited facts, a draft with no citations while facts exist, uncited numerals, gap entities, meta validation, link index, competitor links, em-dash normalization, `---` stripping, duplicate-link stripping.

## Three-model review (editor.py, qa_review.py, config.yaml pipeline.qa)

- Panel: `claude-opus-5-5`, `claude-sonnet-5-5`, `openai:gpt-5.6-sol`. The review does 3 reads cycled over the panel, cross-vendor on purpose ("different models miss different things"). Read effort is medium.
- Read 1 gets code-generated hint blocks. Reads 2 and 3 run without hints so they stay independent of read 1.
- At least 2 valid (parsed) reads are required, otherwise the round fails closed (`MIN_VALID_READS = 2`).
- The union of findings is used, and no single read's decision or score drives the result. The code comment says that about one read in five is anomalously lenient and the union suppresses that outlier.
- The finding matcher (`finding_matcher.md`, a worker model) groups raw findings that describe the same problem and detects repeats of findings a person closed as "not important." Rule: "when unsure, choose new."
- `findings_from`: a group's severity is the maximum across reads, and so is its basis (contradicted > not_in_research > other). If reads disagree on the action, the finding gets `needs_choice` and becomes a proposal.
- A vision picture check runs per image (`visual_checker.md`), alongside code checks (keyword coverage, structure, links).
- The review runs once per click and never loops. Config comment: re-read rounds added 1-6 serious findings each and made up about $5 of about $6 spend (claimed).

## Scoring thresholds

- `editor.md`: start at 100 and deduct Critical 15, Major 7, Minor 3, Nitpick 1. `blocking` is true if there is any Critical or Major finding. APPROVED only when the score is at least 75 and nothing is blocking. Severity is decided by consequence; when unsure, pick the lower one. Secondary keyword coverage findings are always Minor.
  - In the current review flow the per-read score and decision are not consumed (see the union rule above). Findings and their severities drive the outcome.
- `config.yaml` seo.keywords (described as "OUR house thresholds"):
  - Primary keyword at least 3 times. Density ceiling 2.5% is enforced; the 0.5% floor is only reported.
  - Primary keyword in at least 1 H2/H3 and within the first 100 words.
  - Secondary and section keyword coverage at least 50%; LSI coverage at least 30%.
- Meta title 50-70 characters (must differ from the H1); meta description 130-150; H1 at most 10 words.
- Brief: section budgets sum to target_words within 5%; 5-7 H2s (8 max); at most one H3 per section, except roundup entries.
- Writer: length within 10% of target. The editor instead judges length against the measured competitor band, and only exceeding the hard ceiling counts as a Major. Visuals: about 1 per 350 words, 16 max.

## Fix routing and edit verification

- `qa_model.route()` sorts each finding into one of three outcomes:
  - Machine-applied: the (action, kind) pair is in `SAFE` (edit text/keyword/meta, cite fact/link, insert_keyword keyword, redraw/recapture picture) and the target occurs exactly once in the text.
  - Manual: `outline` changes (merge, move or reorder sections) are made by the person in the editor.
  - Proposal: everything else. That covers `needs_choice`, no action, remove_picture, add_picture, a fact edit, any pair not in SAFE, a missing target, insert_keyword with no phrase, or a target found 0 or 2+ times.
- `apply_safe` groups findings by paragraph or picture. Each group becomes its own version, with files copied to `_kept/<id>/` so it can be reverted exactly.
- The fix applier makes an exact string swap ({find, replace}) with no fuzzy matching. Whitespace is normalized only for matching. It rejects an edit if it:
  - drops images or links the fix did not name;
  - introduces a URL outside the research corpus (exact URL, not domain);
  - leaves out the phrase the fix demanded;
  - references an asset that does not exist;
  - smuggles in proper nouns not sanctioned by the fix, article, corpus or product facts;
  - grows more than 3x relative to the anchor (`MAX_GROWTH_RATIO`).
  A retry passes the rejection reason back to the model.
- The edit verifier (`edit_verifier.md`) runs on each change. It asks whether the problem is resolved in the current text and whether the edit introduced a new defect in the touched sentences. It uses the Opus "editor" role; redrawn pictures are re-checked by the vision checker. Its answer is a hint shown beside the change, never a gate.
- Reviewer, matcher and verifier output must be written in ASD-STE100 Simplified Technical English, with exact quotes, so a person can act without opening the article.

## Publishing and approval (AGENTS.md)

- The review state, the person's "Accept this version" and the WordPress state are three separate facts.
- Nothing is sent to WordPress without an explicit `publish` or an accept that sends. A live post changes only with `--update-live`.
- Paid commands print an estimate and do nothing without `--yes`. The operating agent must get the person's agreement first and must never retry paid commands in a loop.
- Every action carries version and review tokens. Stale actions are refused with a reason.

## Reusable for Flapfx

- Precondition gates that stop the run before expensive or meaningless steps (no outline -> no research; no facts -> no writing).
- Two sources of truth: product facts for claims about our own product, and a cited research corpus with explicit gaps for third-party claims. "Silence is not evidence of absence."
- Multi-model unioned review with structured findings (severity, basis, kind, action, exact target). Fail closed below a minimum number of valid reads.
- Safe-action allowlist plus the exactly-once target rule to decide auto-fix vs human proposal.
- Exact-swap fixes with damage guards, and a post-fix verifier used as a hint.
- Simplified-English, quote-the-words fix descriptions for human reviewers.
- Human-only publishing, cost estimates before paid steps, stale-version refusal, and versioned changes with revert.
- A code-measured competitor benchmark instead of model-estimated length targets.

## Not reusable / caveats

- A heavy paid stack (seven services), runs of up to an hour, and a single-process job queue. That is too much for Phase 1 unless Flapfx accepts those costs.
- The persuasion stance ("stay silent about our gaps," "our product first or second in roundups") is a brand-policy choice, not a neutral best practice. Flapfx should decide it explicitly.
- Thresholds are house numbers (the config says so) and are not externally validated.
- Publishing is WordPress-only. The no-FAQ-in-body and no-question-heading rules depend on FAQ structured-data output.
- Model IDs and prices are pinned to late-2026 versions and will drift.
