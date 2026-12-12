# Claude SEO comparison and Codex update

This review covers [AgriciDaniel/claude-seo at b209a09](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f). I reviewed the 29 skill entrypoints, 20 specialist briefs, and 11 optional extension entrypoints at that revision. LeHari SEO 1.1.0 keeps the existing 36 skill names and adds ten workflows that fill gaps. The new instructions and local helper are written for Codex. The project retains both upstream MIT notices.

## Skill mapping

| Claude SEO entrypoint | LeHari SEO decision |
| --- | --- |
| seo | Keep the existing LeHari entrypoint. Expand its routing for broader audits, launches, and regression checks. |
| seo-agentic | Add seo-agent-readiness for accessibility, machine-readable actions, and independently reported experimental checks. |
| seo-audit | Add seo-site-audit for sampling, shared evidence IDs, specialist review, and a combined report. |
| seo-backlinks | Update ahrefs-research with provider coverage, comparable metrics, and manual review of suspicious patterns. |
| seo-bing | Use optional authorized evidence and the existing search or sitemap workflows. |
| seo-cluster | Keep dataforseo-serp, content-coverage, and internal-linking for clustering, coverage, and hub links. |
| seo-competitor-pages | Keep vs-and-alternatives with scoped proof and comparable prices. |
| seo-content | Use proof-kb, unslop-seo, seo-content-brief, and the content review role for provenance and reader value. |
| seo-content-brief | Add a single-page brief for use before drafting. |
| seo-dataforseo | Keep the existing optional DataForSEO workflow and export fallback. |
| seo-drift | Add SEO drift and a deterministic local inspection and comparison tool. |
| seo-ecommerce | Add commerce SEO for product variants, collections, merchant feeds, currency, and stock changes. |
| seo-flow | Route discovery, content, conversion, and launch requests through lehari-seo. |
| seo-geo | Strengthen ai-seo-report with source and measurement limits. Use proof-kb and seo-agent-readiness for their distinct scope. |
| seo-google | Use authorized GSC, PageSpeed Insights, and CrUX evidence through separate skills. |
| seo-hreflang | Expand localization with reciprocity, fallback, and conflicts across rendered artifacts and sitemap data. |
| seo-image-gen | Keep seo-blog-images with available authorized image tools. |
| seo-images | Add LCP image priority, responsive sizes, and layout stability checks to seo-blog-images. |
| seo-local | Add local search SEO, including business types, location evidence, and profile checks. |
| seo-maps | Use seo-local-search for geographic sampling and coverage. |
| seo-page | Extend on-page with local metadata and schema evidence. |
| seo-plan | Keep lehari-seo and blitz-seo for prioritization and phased work. |
| seo-posthog | Accept authorized analytics or exports for lead measurement. |
| seo-programmatic | Add dataset provenance, template eligibility, sample checks, pilot and rollback. |
| seo-schema | Add structured-data checks for visible factual parity, syntax, vocabulary, and eligibility. |
| seo-shopify | Use seo-commerce with authorized Shopify theme or catalog evidence. |
| seo-sitemap | Add sitemap discovery, XML and route reconciliation, and generator checks. |
| seo-sxo | Use on-page, seo-offer-fit, and seo-lead-funnel for intent, experience, and qualified action. |
| seo-technical | Use seo-site-audit, on-page, seo-performance and the technical review role. |

## Specialist agents

| Codex profile | Claude SEO roles reviewed for this work |
| --- | --- |
| lehari-seo-technical | seo-technical, seo-sitemap, seo-drift |
| lehari-seo-content | seo-content, seo-cluster, seo-sxo, seo-flow, seo-visual, seo-image-gen |
| lehari-seo-structured-data | seo-schema |
| lehari-seo-performance | seo-performance, seo-google |
| lehari-seo-local-commerce | seo-local, seo-maps, seo-ecommerce |
| lehari-seo-agent-readiness | seo-agentic, seo-geo |

Provider-specific work from seo-backlinks, seo-dataforseo and seo-posthog stays in targeted workflows so a general audit can run on supplied artifacts. The profiles return findings with shared evidence IDs, URLs, severity, and verification. [Portable briefs](../plugins/lehari-seo/skills/seo-site-audit/references/audit-reviews.md) and [native Codex profiles](../.codex/agents/) reflect the same six lanes.

## Extensions and data

Ahrefs and DataForSEO already have specialized workflows. Bing Webmaster, Firecrawl, Matomo, PostHog, Profound, SE Ranking, Shopify, Unlighthouse, and Banana are possible upstream data or tool sources. This update uses available approved data, including exports, and documents useful fallbacks. It adds no vendor package, credentials, or background job. When a provider is needed, verify its current access, scope, terms, and cost. [Data and providers](data-sources.md)

## Changes to audit methodology

- Use coverage and exact observations before priority. A missing field-data or authorization result stays visible as an untested check.
- Check current product and rich-result requirements at the original documentation. Keep agent accessibility, experimental tool support, citation, and ranking claims distinct.
- Inspect and compare local captures without a crawl service. Include HTTP and header observations when the capture has them. Verify uncertain or material changes against an authorized rendered route.
- Keep the writing, staged testing, fixes, and any public publishing within the user's requested scope. Use reviewable diffs for changes.
