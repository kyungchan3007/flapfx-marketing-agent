# HussainHaider/content-foundry — analyst note

- URL: https://github.com/HussainHaider/content-foundry @ 615f374bac18610dd415f900ade974e463780a94
- License: none (GitHub API null; no LICENSE file in clone; README/pyproject state none). raw_stored=false; paraphrase only.
- Popularity: 0 stars / 0 forks; pushed 2026-07-04. README self-describes as "production-grade"; no outcome metrics found (claimed, unverified).
- Collected 2026-12-03. Code read only; nothing executed.

## Architecture
LangGraph `StateGraph` (backend/graph/builder.py), shared `ContentState` TypedDict (backend/graph/state.py).

```
START -> rag_retriever -> trend_researcher -> planner -> plan_review (optional HITL interrupt)
      -> Send() fan-out per calendar entry -> blog / social / email / ad writers (parallel)
      -> qa -> [rejected & round<2] -> back to the specific writer(s) with feedback
            -> else publisher -> END
```
- LLM factory (backend/llm.py): GPT-4o primary, Claude Sonnet fallback via `with_fallbacks`; tools bound per-model before wrapping.
- Per-agent temperatures: research 0.3, planner 0.4, writers 0.7, QA 0.1.
- RAG: brand docs (PDF/TXT/MD) -> 800-char chunks, 120 overlap -> voyage-3 -> Qdrant `brand_content`; retriever pulls top-6 for a fixed "style guide / tone / examples" query + audience + brief.
- Publishing: Notion (Status=Draft) for blog/email/ad, Buffer for social, local .md fallback; separate FastAPI service creates Storyblok *draft* stories with deterministic slugs and runtime schema discovery.
- CLAUDE.md is a developer guide for Claude Code (commands, architecture, gotchas) — not a marketing prompt; not counted as a prompt record.

## Prompts analyzed (13 records; see prompts.jsonl)
| Record | File | Type |
|---|---|---|
| rag-retriever-query | backend/rag/retriever.py | template |
| trend-researcher-research | backend/agents/trend_researcher.py | agent_prompt |
| trend-researcher-extract | backend/agents/trend_researcher.py | template |
| planner-system | backend/agents/planner.py | system_prompt |
| plan-review-hitl | backend/agents/plan_review.py | workflow_config |
| writers-shared-context | backend/agents/writers.py | template |
| blog-writer / social-writer / email-writer / ad-writer | backend/agents/writers.py | system_prompt |
| qa-agent | backend/agents/qa_agent.py | eval |
| revision-router | backend/graph/builder.py | workflow_config |
| publisher-routing | backend/agents/publisher.py | workflow_config |

## Notable prompt-engineering techniques
1. **Two-phase agentic research** (trend_researcher.py): tool-bound LLM chooses its own Serper web/news queries (cap 5 iterations), then an *un-bound* LLM gets the transcript plus an extraction prompt demanding JSON with exactly 10 keywords, 5 competitor gaps, short summary. Unbinding prevents further looping. Queries logged for audit.
2. **Strategic "notes" hand-off** (planner.py): each calendar entry carries a notes field the prompt calls critical — hook, pain point, competitive positioning — acting as a mini creative brief per writer.
3. **Channel-specific structural contracts** (writers.py): blog = keyworded H1, meta <=155 chars, 2-3 sentence hook, 3-5 H2, bullets where useful, CTA, 900-1200 words, "specific, useful, opinionated". Social/email/ad have equally explicit format and length rules.
4. **Revision injection** (writers.py `_build_context`): on QA rejection the writer prompt gets a block stating the draft failed, the per-piece issues, and an instruction to address every one.
5. **LLM-judge with anti-anchoring** (qa_agent.py): schema example includes a failing case with explicit "never copy example values"; instructions forbid identical/placeholder scores, give a realistic range, require score/pass consistency, and demand concrete actionable feedback. Code then clamps scores and forces passed pieces to >=0.75.
6. **Per-piece feedback keying** (`channel::topic`) so parallel same-channel pieces don't swap feedback; covered by tests.

## Workflow & validation rules
- QA criteria: brand voice (all), SEO structure (blog: natural keywords, H1, meta <155, H2s), channel fit (lengths/sections/CTA, ad char limits, no spam words), usefulness/specificity. Pass >=0.75.
- Max 2 revision rounds; after the cap, rejected pieces are still published (to drafts).
- HITL: `require_approval` pauses after planning; reviewer may edit the calendar table before writers run.
- Tests: tests/test_graph.py (routing, fan-out, checkpointer), test_qa_agent.py, test_plan_review.py, test_tools.py, test_ingest.py, test_storyblok_publishing.py; CI runs ruff + pytest.

## Reusable for Flapfx
- Pipeline shape: research -> calendar/plan -> **human approval** -> draft -> judge -> targeted revision -> **draft-status publish**.
- Blog system-prompt structure (H1/meta/hook/H2/CTA/word range) as a baseline template.
- QA judge prompt pattern (rubric + threshold + actionable feedback + anti-anchoring) and the generator-critic loop with cap.
- Agentic keyword/competitor research with query audit trail (but augment with real SEO data).
- Draft-first publishing to a CMS with idempotent slugs.

## Not reusable / caveats
- Writers get **no research facts or sources** -> ungrounded claims; there is no fact-check step. Flapfx needs grounding + citation (see varaddjoshi source for that pattern).
- Revision Send() replaces keywords/CTA with empty values and notes with only the feedback, so rewrites lose the original SEO targets (builder.py `route_after_qa`).
- Keyword "value" is LLM judgment over Serper snippets; no volume/difficulty/intent data.
- Length/character limits checked only by the LLM; should be code-validated.
- Brand context truncated by raw character count (800-1500 chars), not by relevance budget.
- Email/ad/social channels outside Flapfx's blog-first scope (social useful later).
- No performance analytics or content refresh loop.
