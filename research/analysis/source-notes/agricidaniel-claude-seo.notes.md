# agricidaniel-claude-seo — analyst note

Repo: https://github.com/AgriciDaniel/claude-seo @ b209a097 (MIT, 34.3k stars, pushed 2026-12-01). Raw subset: datasets/raw/agricidaniel-claude-seo (19 files, content-related only).

## Architecture
- `skills/seo/SKILL.md` orchestrates 28 sub-skills and 20 subagents. `/seo audit` captures a shared raw corpus once (`{domain}-audit/raw/`) and spawns parallel subagents (technical, content, schema, geo, cluster, backlinks, conditional google/local/ecommerce/drift) that write `findings/*.md|json`; synthesis uses a 10-principle PERCEIVE-ANALYZE-VALIDATE-ACT framework (`references/thinking-framework.md`); fix kit marks unverified facts "TO CONFIRM".
- Analysis-first; writing limited to `seo-content-brief`.

## Techniques worth noting
- `skills/seo-content/SKILL.md`: Google's who/how/why test as the first content check; word counts are "coverage floors, not targets"; no density target; Flesch flagged as non-ranking proxy; AI content judged by quality markers, not authorship; watermark cleanup only for the user's own drafts, refuses laundering third-party content; honest scoping citing Google's "third-party SEO tools" doc.
- `agents/seo-content.md`: deterministic checks are advisory (never an "AI detector" verdict); cross-page fact consistency (about/pricing/bios); templated-metadata detection.
- `skills/seo-content-brief/SKILL.md`: information gain marked non-negotiable; website-relevance rule.
- `references/quality-gates.md`: programmatic/location pages warn at 30, hard stop at 50 without justification, 60%+ unique content.
- Google update questions answered from a bundled primary-source ledger, not model memory.

## Flapfx relevance
- Medium-high as a QA/audit layer. Flapfx already has 22 currency and 39 country template pages: scaled-content guard and templated-metadata check apply directly; cross-page fact consistency fits data-heavy pages (e.g., thresholds $200/$150 must match everywhere).
- Not a blog writer; GEO section includes third-party statistics (claimed, unverified) and llms.txt advice that Google says it does not use.
