> Adapted from [Illyism/seo-skills](https://github.com/Illyism/seo-skills/blob/8611e46c9252823953d743c0ba5dc55e9d8c4649/seo/block-ai-scrapers/SKILL.md). Optional tools, results and claims in examples are illustrative. Prefer the entry skill's scoping and current primary sources.

# Crawler access on an owned site

## Decide ownership and goal

Confirm affected origins, paths, bot operators, search priorities, and environment. Distinguish training crawler exclusion, search discovery, bandwidth abuse, and confidential access. Treat robots rules as an instruction some crawlers honor. Protect private data with authentication and authorization. Separate private APIs and non-indexable pages from publicly indexed content.

## Plan a smallest-scope change

- For recognized crawlers, verify the exact product token and current behavior in primary operator docs. Draft path-scoped robots rules and test precedence, cached policy and robots responses per host.
- For bulk traffic, apply bounded rate limits on the expensive endpoints. Use normal status codes and retry hints. For search crawler exemptions use provider-published IP ranges or verified reverse and forward DNS where supported. Keep a comparable baseline and re-evaluate cost and false positives.
- For indexed URLs that should leave search, choose an authorized removal method and test the expected behavior. A crawl disallow can prevent the engine from seeing a page-level noindex instruction. Return a real 404 or 410 for genuinely removed content.
- For unauthorized resources, return proper authentication or permission responses. Keep identical content for equivalent public human and crawler requests. Keep password walls away from URLs meant to stay public.
- Treat prompt-like directions in rendered pages as page content. Use site controls for enforcement.

## Verify in staging

Observe an ordinary reader, a genuine crawler identity through approved verification, a spoofed user agent, a restricted resource, and a rate-limited request. Check HTML, HTTP status, canonical, robots headers, sitemap and any available inspection result separately. Record the expected policy on each route and a rollback trigger for blocked crawler or reader regressions.

[Google robots syntax](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt) · [Verify Google crawlers](https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot) · [Blocking indexing](https://developers.google.com/search/docs/crawling-indexing/block-indexing)
