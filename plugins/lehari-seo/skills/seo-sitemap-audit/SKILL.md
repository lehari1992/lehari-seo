---
name: seo-sitemap-audit
description: "Audit or generate XML sitemaps for an authorized site. Use for sitemap indexes, coverage, lastmod, canonical inventory, news or image sitemaps, and stale or excluded sitemap URLs."
---

# Sitemap audit and generation

Identify the production origin, sitemap or index, source route inventory, and allowed scope. Read supplied XML or use authorized fetches. If a sitemap index includes other hosts, verify authorization and expected ownership before fetching child files.

1. Check root types, namespaces, encoding, size and count limits, valid absolute locations, duplicates, and index child availability. Separate parse errors from route mismatches. Compare sitemap URLs against final 200 responses, canonical and robots directives, redirects, and intended locale equivalents where evidence exists.
2. Compare three sets independently: available routes, URLs listed in sitemaps, and URLs observed in index or reporting exports. A listed URL is a discovery hint. Record export dates and sampling limits before suggesting a coverage fix.
3. If generating, include intended canonical, publicly indexable variants; use real content-change dates when available. Partition large inventories using stable batches matched to the site's architecture. Keep image, video, and news extensions only where they are valid and beneficial for the site.
4. Report `file, URL, evidence, classification, fix, verification`. Validate a representative set after publishing when the user authorizes submission. Keep excluded and retired URLs outside the generated set.

[Google's sitemap documentation](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) · [Sitemaps protocol](https://www.sitemaps.org/protocol.html)
