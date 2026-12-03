# varaddjoshi/AI-Content-Marketing-System — analyst note

- URL: https://github.com/varaddjoshi/AI-Content-Marketing-System @ 1f81a6d69e5f324bde70deb31b26ccfdb33f6ec0
- License: none (GitHub API null; no LICENSE file in clone; README does not state one). raw_stored=false; paraphrase only.
- Popularity: 0 stars / 0 forks; pushed 2026-05-27. No measured results; "publish-ready" / auto-correction claims are unverified.
- Collected 2026-12-03. Code read only; nothing executed.

## Architecture
Plain Python, no framework (main.py loads modules via importlib and calls them in order):

```
topic -> [1] Researcher (Tavily 6 results + ChromaDB 5 brand chunks -> JSON research brief)
      -> [2] Strategist (JSON content brief: title, audience, core argument, tone, ~1400 words, 4-H2 outline, CTA)
      -> [3] Writer (grounded article, inline [N] citations, code-built References)
      -> [4] Fact Checker (check -> correct flagged claims only -> re-check; hallucination risk low/med/high)
      -> [5] SEO (metadata only)
      -> PDF article + PDF audit report + JSON sidecar
```
- Prompts centralized in utils/prompts.py; task/schema detail in each agent's user-message f-string.
- LLM client (utils/llm_client.py): provider-agnostic (Anthropic/OpenAI/OpenRouter/Groq/Gemini), rate-limit retries, fallback chain defaulting to free OpenRouter models; `generate_json` appends strict JSON rules at temp 0.1 and retries once.
- RAG (knowledge/): .docx/.txt brand docs -> 5-sentence chunks, 1-sentence overlap -> all-MiniLM-L6-v2 -> persistent ChromaDB.

## Prompts analyzed (11 records; see prompts.jsonl)
| Record | File | Type |
|---|---|---|
| brand-voice | utils/prompts.py | template |
| researcher | agents/researcher.py (+ prompts.py) | agent_prompt |
| strategist | agents/strategist.py (+ prompts.py) | agent_prompt |
| writer-system | utils/prompts.py | system_prompt |
| writer-user-template | agents/writer.py | template |
| fact-checker-system | utils/prompts.py | system_prompt |
| fact-checker-check | agents/fact_checker.py | eval |
| fact-checker-correct | agents/fact_checker.py | template |
| seo-metadata | agents/seo.py (+ prompts.py) | agent_prompt |
| json-enforcement | utils/llm_client.py | template |
| pipeline | main.py | workflow_config |

## Notable prompt-engineering techniques
1. **Source-only grounding chain**: researcher may only use facts in provided sources; strategist may not introduce facts beyond the brief; writer must take every claim/stat/name from the source block, omit when unsure, and "fewer accurate facts beat many wrong ones" (utils/prompts.py).
2. **Numbered source registry built in code** (agents/writer.py): web sources numbered first, then brand chunks; the References section is pre-rendered in Python and handed to the model to append, so URLs cannot be fabricated. Same registry is passed to the fact checker.
3. **Two-pass fact check with surgical correction** (agents/fact_checker.py): pass 1 returns flagged claims with issue + suggested replacement, verified claims and a risk level; correction prompt rewrites only flagged claims (reusing the writer persona for voice consistency, temp 0.3); pass 2 re-checks. Explicit no-flag policy (opinions, analogies, paraphrased-but-present claims) reduces false positives.
4. **Anti-AI-slop brand voice block** (utils/prompts.py BRAND_VOICE): friendly-expert tone, sentence-length variety, no em-dashes, banned cliche list, no repeated sentence openers, few intensifiers, explain jargon, open with scene/question not definition, prose without bullets, self-check "would a real person write this?".
5. **Brief-before-draft**: strategist outputs core argument + per-section purpose/points/brand fact; writer prompt renders this as a structured outline.
6. **Separation of concerns for SEO**: SEO agent explicitly forbidden to edit the article; word count/reading time computed in code, not by LLM.
7. **Input trimming** to control prompt size (strategist top-N items, SEO 100-word excerpt).

## Validation rules
- Fact check: flag claims absent from both brand and web sources; treat [N]-cited claims as sourced; output risk rating; HIGH risk -> console warning (non-blocking).
- JSON: strict format suffix, parse, one retry with shorter-values preamble, then error.
- SEO limits (title <60, description <120, slug <=60) prompt-only.
- Style rules prompt-only; no regex lint. No test suite in repo.

## Reusable for Flapfx
- Grounded blog writing with numbered sources + code-generated references.
- Fact-check -> targeted correction -> re-check loop and the audit report as a human-review artifact.
- Banned-phrase / no-em-dash style rules (convert into a programmatic lint).
- Strategist content brief schema (title, audience, core argument, tone, outline w/ purpose, CTA).
- Metadata-only SEO step pattern (but feed real keyword research upstream).

## Not reusable / caveats
- Fact checker truncates article to 4000 chars and sources to 2000 chars each -> long posts only partially verified.
- Any claim carrying an [N] marker is treated as sourced, so mis-citations slip through.
- Leftover hardcoded client-specific RAG queries (health-brand study terms) in fact_checker.py; wellness exclusions and "no medical claims" rule are domain-specific.
- Writer prompt says brand claims must match sources "word for word" while fact checker accepts paraphrase — inconsistent policy.
- SEO is shallow (post-hoc metadata, single topic query, no keyword research, no on-page checks, no internal links).
- No publishing, approval gate, analytics or refresh; default free-model fallback chain may degrade quality.
