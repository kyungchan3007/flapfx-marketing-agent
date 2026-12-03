# google-search-central-spam-policies — analyst note

Source: https://developers.google.com/search/docs/essentials/spam-policies (last updated 2026-11-23 UTC; CC BY 4.0 footer verified). Paraphrase only.

## Policies most relevant to a blog agent
- Scaled content abuse: many pages made mainly to manipulate rankings with little value, regardless of method — e.g., mass AI generation, scraping/rewording feeds or search results, stitching pages together, spreading across sites to hide scale, keyword pages that make no sense.
- Keyword stuffing: unnatural repetition, lists of places/numbers.
- Hidden text/links (accordions, tabs, screen-reader text are fine).
- Doorway pages: near-duplicate pages (e.g., per city) funnelling to one destination.
- Scraping: republishing others' content without added value.
- Thin affiliation, site reputation abuse, expired domain abuse (less relevant to Flapfx today).
- Machine-generated traffic: automated queries to Google (e.g., scraping results for rank checking) violate policies and ToS.
- Misleading functionality; user-generated spam (relevant if comments are added).

## Checks derived
- Batch-generation guard with per-page uniqueness test and cap (Flapfx has templated currency/country pages; adding per-entity blog posts multiplies risk).
- Keyword-repetition and hidden-text lint.
- Rank tracking only via Search Console/API, never by scraping Google.
- See consolidated checks in google-search-central-helpful-content.notes.md.
