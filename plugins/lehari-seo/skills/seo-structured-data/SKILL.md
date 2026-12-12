---
name: seo-structured-data
description: "Inspect or generate truthful JSON-LD and validate Schema.org and search-feature requirements. Use for schema, structured data, rich results, JSON-LD, entities, products, articles, or breadcrumbs."
---

# Structured data audit

Inspect the rendered page and generator or template. Record JSON-LD syntax errors, duplicate or contradictory entities, supported format, and page intent. Use the local `seo-site-audit` HTML inspector for JSON-LD syntax and observed types. That helper does not analyze Microdata or RDFa. Check other formats if present.

1. Map each entity to its visible page facts. Use stable IDs on one canonical origin when the same entity recurs. Verify relationship, address, author, availability, prices, currency, media dates, and ratings from authorized sources. Omit unsupported facts, and report unknowns as a list for the owner.
2. Separate valid JSON, Schema.org semantics, search-feature eligibility, and observed rich-result display. Verify current eligible types and required properties in the platform's primary docs. Use the Schema Markup Validator for vocabulary and a relevant first-party eligibility test when possible. A syntax pass cannot demonstrate appearance in search.
3. Generate the smallest patch needed, with assertions for representative templates. Check field parity after render and sample products, locales, and status changes. Retain the original model if external consumers use valid markup without a current search enhancement.

Return `URL, type, observed evidence, issue, fix, test`. Show missing facts and present rich results as eligibility only. [Google's structured data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) · [Schema.org Validator](https://validator.schema.org/)
