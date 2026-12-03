# anthropics-knowledge-work-plugins (marketing plugin) — analyst note

Repo: https://github.com/anthropics/knowledge-work-plugins/tree/main/marketing @ 7c79abd1 (Apache-2.0; repo 37.5k stars; pushed 2026-12-02). Raw: datasets/raw/anthropics-knowledge-work-plugins (13 files; .mcp.json excluded).

## Structure
- 8 skills: `content-creation` (background knowledge, not user-invocable), `draft-content`, `brand-review`, `seo-audit`, `competitive-brief`, `campaign-plan`, `performance-report`, `email-sequence`.
- Tool-agnostic `~~category` placeholders (CONNECTORS.md) mapped to MCP servers (Ahrefs, Similarweb, HubSpot, Amplitude, Supermetrics, Klaviyo, Notion, Canva, Figma, Slack).
- No subagents, no scripts, no gates.

## Patterns
- `draft-content`: ask for type, topic, audience, 2-4 key messages, tone, length before drafting; announce when configured brand voice is applied; case study asks the user for metrics and uses placeholders for quotes rather than inventing them.
- `brand-review`: always-on legal/compliance flags — unsubstantiated superlatives, missing disclaimers on financial/health claims, comparative claims, regulated language, unattributed testimonials, close paraphrase.
- `content-creation`: blog skeleton (headline <=60 chars, 100-150 word intro hook, 3-5 H2, 75-100 word conclusion + CTA), one evidence item per section, keyword placement list, 2-3 internal / 1-2 external links.
- `performance-report`: metric definitions for SEO and content marketing.

## Flapfx relevance
- Medium. Reusable: input contract, placeholder-not-fabrication habit, legal/compliance flag list (Flapfx already states "not a prediction, not investment/financial advice").
- Gaps: no fact-checking, no SEO quality gate, English-centric numbers; GA-based metrics don't fit Flapfx's cookie-less analytics.
- This is the same plugin family available locally as `marketing:*` skills in this environment (not compared byte-wise).
