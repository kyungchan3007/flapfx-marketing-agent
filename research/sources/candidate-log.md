# Additional sources — candidate log (collected 2026-12-03)

Scope: references beyond the 7 already covered (coreyhaines31/marketingskills, RightBlogger/bloggingskills, alirezarezvani/claude-skills, anadecastrob/blog-seo-writer-agent, tymoshenko-dmytro/seo-writer-agent, HussainHaider/content-foundry, varaddjoshi/AI-Content-Marketing-System).
Discovery: `gh search repos` (queries: "seo stars:>200", "claude-seo", "geo seo claude stars:>50", "blog agent stars:>200", "content marketing agent stars:>100", "marketing skills claude stars:>100", plus CrewAI/LangGraph content-writer queries), `gh api` for metadata, WebSearch/WebFetch for web docs. Stars are popularity only.

## Analyzed (outputs in $SP/out/<source_id>.*)

| source_id | Type | License | Raw stored | Prompts | Why included |
|---|---|---|---|---|---|
| thecraighewitt-seomachine | GitHub (7,658★, pushed 2026-10-23, sha 120e7b46) | MIT | yes, 48 files | 18 | Full blog pipeline: research -> write -> scored revise loop -> review-required -> WordPress draft; GSC/GA4 priority queue |
| agricidaniel-claude-blog | GitHub (2,958★, pushed 2026-12-03, sha cb1e6b60) | MIT (+NOTICE Apache attributions) | yes, 76 files | 13 | Blocking reviewer delivery contract, evidence-gated templates, fact-check, claim fidelity, decay |
| agricidaniel-claude-seo | GitHub (34,306★, pushed 2026-12-01, sha b209a097) | MIT | yes, 19 files (content subset) | 6 | Who/how/why content audit, scaled-page hard stop, templated-metadata and cross-page fact checks |
| anthropics-knowledge-work-plugins (marketing/) | GitHub, official Anthropic (37,546★ repo, sha 7c79abd1) | Apache-2.0 | yes, 13 files | 8 | Official marketing plugin: input contract, brand-review legal flags |
| google-search-central-helpful-content | Google doc (updated 2026-10-05) | CC BY 4.0 (verified) | no (lead instruction) | 0 | People-first, who/how/why, E-E-A-T, no word count; consolidated quality-check list lives in its notes |
| google-search-central-gen-ai-content | Google doc (updated 2026-12-01) | CC BY 4.0 (verified) | no | 0 | AI content review incl. metadata, disclosure |
| google-search-central-spam-policies | Google doc (updated 2026-11-23) | CC BY 4.0 (verified) | no | 0 | Scaled content abuse etc. |
| google-seo-starter-guide | Google doc (updated 2026-12-01) | CC BY 4.0 (verified) | no | 0 | Baseline + myths list |
| google-search-central-ai-optimization-guide | Google doc (updated 2026-12-02) | CC BY 4.0 (verified) | no | 0 | Official GEO/AEO stance; "not necessary" list |
| google-search-quality-rater-guidelines | Google PDF (Sept 11, 2025) | Copyright 2025 Google, no open license | no | 0 | E-E-A-T, YMYL, MC effort/originality, 4.6.5/4.6.6, filler |
| animalz-content-refresh | Practitioner (Jimmy Daly, Animalz; updated 2026-05-01) | © Animalz, no license | no | 1 | Concrete refresh triggers and refresh/consolidate/prune rules |
| orbitmedia-web-content-checklist | Practitioner (Andy Crestodina, Orbit Media; updated 2025-09-04) | no license stated | no | 1 | 22-point checklist + AI audit prompt shape |

Totals: 47 prompt records; 156 raw files stored (incl. LICENSE/NOTICE) + 4 SOURCE.md.

## Considered, not analyzed (reason)

| Candidate | Status | Reason |
|---|---|---|
| anthropics/skills (203,740★) | rejected | No marketing/SEO/blog skills (document, design, dev skills); repo-level license null with per-skill licenses; low relevance. Cloned for inspection only. |
| zubair-trabzada/geo-seo-claude (12,088★, MIT) | cloned, not analyzed | GEO-first site audit; overlaps claude-seo `seo-geo`; not blog-writing. Candidate for a later GEO/SEO phase. |
| Ryze-AI-Adgent/open-seo-mcp-claude-skills (10,844★, MIT) | not analyzed | SEO audit/rank tracking via MCP; analytics phase candidate. Very rapid star growth not verified as organic. |
| Ryze-AI-Adgent/marketing-engineering-skills (8,613★) | rejected | No license detected -> no raw storage; overlaps covered skill packs. |
| every-app/open-seo (29,509★, MIT) | rejected | Semrush/Ahrefs alternative app, not prompts. |
| Illyism/seo-skills (2,298★, MIT), kostja94/marketing-skills (1,162★), boringmarketer/boring-marketing-skills (956★), OpenClaudia/openclaudia-skills (754★), zubair-trabzada/ai-marketing-claude (2,971★), gooseworks-ai/goose-skills (1,380★) | not analyzed | Further SKILL.md packs largely overlapping coreyhaines31/claude-seo patterns; lower marginal value. Could be sampled later. |
| microsoft/content-generation-solution-accelerator (261★, MIT) | not analyzed | Azure multi-agent marketing content accelerator; enterprise/Azure-specific; possible later reference for multi-agent orchestration. |
| crewAIInc/crewAI-examples (6,162★) | rejected | License null via API; no raw storage possible; generic examples. |
| CrewAI/LangGraph "content writer" repos from search (e.g., balajianand514/content-writer-langgraph, gokborayilmaz/seo-content-agent-team) | rejected | 0-1★, no evidence of use, thin prompts. |
| Orbit Media /blog/blog-post-checklist/ | inaccessible | HTTP 404; replaced by the web-content checklist URL above. |
| Google "AI features and your website" doc | not analyzed | Covered in substance by the AI optimization guide; preview-control details only. |

## Cross-source observations
- Repos disagree with Google on numeric targets: seomachine enforces 2000+ words and 1-2% density; claude-blog and claude-seo explicitly reject word-count/density quotas, matching Google's helpful-content and starter guide.
- Repos promoting "AI-specific" formatting (chunking, llms.txt) conflict with Google's AI optimization guide "not necessary" list (for Google Search; other engines unverified).
- Watermark/AI-tell scrubbing appears in two repos; only claude-seo limits it to the user's own content. Google asks for disclosure where readers would expect it.
