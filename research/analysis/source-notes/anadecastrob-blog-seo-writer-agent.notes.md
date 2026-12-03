# anadecastrob/blog-seo-writer-agent: analyst note

- Repo: https://github.com/anadecastrob/blog-seo-writer-agent @ 0034f4d0626f860ed5894de33069461e5ecdd189 (MIT)
- Popularity: 0 stars, 0 forks, last pushed 2026-06-23. No results claimed beyond a list of target success metrics.
- Files: README.md, LICENSE, blog-seo-writer.md (EN, 20 KB), blog-seo-writer.pt-BR.md (pt-BR, 22 KB). All raw-copied to datasets/raw/anadecastrob-blog-seo-writer-agent/.
- Analyzed: 2 artifacts (EN agent prompt, pt-BR translation).

## Architecture

One monolithic Claude Code subagent definition (frontmatter: name, description, tools = WebFetch/WebSearch/Read/Write/Edit/Bash, color, emoji, vibe) that can also be pasted as a system prompt. It has no sub-skills, no persistent context and no code. The `.docx` export assumes python-docx (plus openpyxl for xlsx GSC exports) is installed.

Section order in `blog-seo-writer.md`: Role Definition -> Identity -> Core Mission -> Monthly Operating Mode (Stages 0-2) -> Search Console Analysis -> Delivery as .docx -> Yoast SEO Standard -> Humanized Writing Style -> Pillars 1-5 -> High-CTR Title Creation -> Post-Publishing -> Final Delivery Checklist -> Communication Style -> When to Use -> Success Metrics.

## Workflow

1. Stage 0: confirm the company and the strategic blog focus. If the agent does not know the company, it web-searches it and confirms its understanding in 1-2 sentences.
2. Stage 1: web research (industry news, the month's seasonal dates, trending questions, People Also Ask), cross-referenced with the monthly GSC export when one is provided. It outputs exactly 8 topics, each with a working title, a long-tail focus keyword, a "why now" reason and the search intent.
3. Mandatory STOP: the user approves, rejects or swaps topics. Nothing is written before approval.
4. Stage 2: for each approved topic, apply Pillars 1-5 and write one `.docx` per post. A Yoast block (focus keyphrase, SEO title, slug, meta description) sits on top, then a separator line with paste instructions, then the body in native Word Heading 1/2/3 and list styles, with `[IMAGE: ... | ALT TEXT: ...]` markers, link indications and a CTA.
5. Post-publishing advice: request indexing in GSC and track positions.

## Notable techniques

- An approval checkpoint between ideation and writing, stated with emphasis ("Never write the articles before the user approves the topics"). Topic proposals are shown in chat, not as files.
- GSC export triage (section "Search Console Analysis"):
  - High-impression, low-click terms (position about 5-20) become focus keywords.
  - Top-3 terms are reinforced to defend them.
  - Real long-tail queries become H2/H3.
  - Gaps become new topics.
  - The agent always reports which GSC terms each post used. This transparency rule is reusable.
- The delivery artifact separates CMS-panel metadata from the paste-ready body, with an explicit "everything below this line" marker. This avoids users pasting the metadata into the post.
- "Write the title last," with several brainstormed variants and different titles per channel (SEO vs social).
- A detailed self-applied delivery checklist (markdown checkboxes) grouped by topic, content, on-page, delivery, links and closing.
- Localization: the same agent ships in English and Brazilian Portuguese.

## Validation rules

All of these are self-checks inside the prompt. Nothing is automated.
- Minimum of 1,200 words (excluding the Yoast block); 100-300 words per H2; paragraphs of 2-3 lines.
- Keyword placement: SEO title (keyword first), slug, meta description, H1, at least one H2, first 100 characters, and at least one image alt text. Density about 0.5-2.5%.
- SEO title 55-70 characters (ideally 60 or fewer); meta description 140-160 characters.
- At least 1 internal and 1 external authority link; 3-5 images with alt text in WebP.
- No em or en dashes in the body. Transition words are required in most paragraphs.

## Weaknesses and contradictions observed

- No anti-fabrication or citation requirement anywhere. There is no rule against inventing statistics, and the intro technique even suggests opening with "a striking statistic." That is risky without sourcing rules.
- It presents SEO heuristics as facts: "Google tends to read deeper, longer content as higher value"; fixed keyword-density ranges; video "is a positive ranking factor"; "match or beat competitor word count." These are unverified, and other analyzed sources (RightBlogger) explicitly reject word-count targets.
- The mandatory transition words ("moreover," "furthermore," "consequently") are exactly the stiff connectors the RightBlogger rulebook flags as AI tells. The no-dash rule and the transition rule pull in different directions.
- The conclusion "recaps the main points." Other sources treat recap closes as an AI-shape tell.
- The pt-BR version allows an em dash (travessao) as a title separator, contradicting its own no-dash rule. The English version allows only a colon.
- No persistent brand context, product facts or content inventory, so internal links are only "indicated," never verified.

## Reusable for Flapfx

- The monthly cadence: a batch of N topics with "why now" and intent, followed by a human approval gate before any writing cost is spent.
- The GSC-export triage buckets and the rule to report which real queries each post targets.
- Separating CMS metadata (SEO fields) from the body in the deliverable. The format would change to whatever CMS Flapfx uses.
- The localized-prompt approach, if Flapfx publishes in more than one language.

## Not reusable / why

- `.docx` + WordPress + Yoast coupling. This is only relevant if Flapfx's blog runs on WordPress; the CMS is unverified for Flapfx.
- The writing-style rules, because they conflict with stronger anti-AI-tell guidance from other sources.
- Length and density heuristics stated as facts.
- The lack of fact-checking and of persistent context, which makes it unsuitable as a base architecture. It is useful only as a lightweight workflow reference.
