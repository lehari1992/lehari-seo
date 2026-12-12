---
name: seo-localization
description: Plan and verify search-friendly multilingual or multi-region website changes, including locale intent, URL routing, canonical tags, hreflang, sitemaps, and localized conversion paths.
---

# SEO localization

Map the desired markets, languages and currencies, versions that actually exist, and applicable business or service boundaries. Use current search evidence for each locale when available. Names, queries, terminology and conversion friction can vary across markets even when content is written in the same language.

1. Make an explicit matrix with stable URL, primary locale, search intent, canonical and alternate destinations. Localize the relevant proof, units, CTA and contact or purchase path. Avoid adding alternate URLs that resolve only as generic stubs.
2. On genuinely equivalent locale pages, use valid language and optional region combinations, self-canonical indexable URLs when appropriate, reciprocal alternates and stable `x-default` only when a suitable fallback exists. Choose a supported implementation that matches the site's current rendering pipeline.
3. Verify sample routes from the rendered HTML or the chosen sitemaps. Check HTTP response, robots, final canonical, and the return path from each alternate. Compare declared locales between HTML, response headers when in use, and sitemap. Note inconsistent or missing pairs by source and locale. Inspect actual routes before treating an apparent fallback as equivalent. Check mobile/small viewport copy and the lead or checkout route for the market. Coordinate redirects with `domain-migration` if paths are changing.
4. Record the baseline by locale or market, test a limited pilot, and choose checks for indexing signals, intent fit, and qualified actions. Retain a route-level rollback.

Deliver a locale matrix, prioritized page briefs, validation evidence, and implementation diff when requested. [Google's localized versions guide](https://developers.google.com/search/docs/specialty/international/localized-versions)
