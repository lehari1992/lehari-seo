# LeHari SEO

**46 SEO, content, and conversion workflows in one Codex plugin, with six specialist review roles.**

I’m Haris Memić (LeHari), an architect and founder based in Shenzhen. I built this Codex edition for site work that ends in a decision I can act on. Give it a website and a repository, a Search Console export, or a page that attracts the wrong leads. It can turn that input into a prioritized fix, a reviewable draft, or a small experiment that connects search traffic to a real action.

LeHari SEO packages 32 workflows adapted from Ilias Ism’s MIT-licensed [seo-skills](https://github.com/Illyism/seo-skills) with LeHari conversion and localization workflows plus ten additions inspired by Claude SEO. Provider-free workflows run with supplied inputs and ordinary Codex tools. Some specialized reports use optional search, analytics, or media providers.

[Install](#install) · [Try it](#try-it) · [All 46 skills](#all-46-skills) · [Data and providers](docs/data-sources.md) · [Upstream review](docs/upstream-review.md) · [Claude SEO comparison](docs/claude-seo-review.md)

## Install

### Codex CLI

Run these commands from a terminal with Codex CLI installed.

```bash
codex plugin marketplace add lehari1992/lehari-seo
codex plugin add lehari-seo@lehari-tools
codex plugin list --marketplace lehari-tools
```

Start a new Codex conversation from the target website repository and invoke `$lehari-seo`. To begin with a specific workflow, select its name in the skill picker or use its `$skill-name` in the prompt.

### Install from a local clone or download

1. Clone this repository, or download and extract it.
2. Open a terminal in the extracted repository root, where `.agents/plugins/marketplace.json` is located.
3. Run the local commands below and start a new Codex conversation.

```bash
codex plugin marketplace add .
codex plugin add lehari-seo@lehari-tools
```

In ChatGPT desktop for Codex, look for **LeHari SEO** under the **LeHari Tools** marketplace after adding the source. For a repo-scoped setup open this folder as a project. Its repo marketplace and Codex config enable the plugin for that project. [Codex plugin packaging and local marketplace docs](https://developers.openai.com/plugins/build/plugins)

### Update an existing installation

`codex plugin marketplace upgrade lehari-tools` refreshes the GitHub marketplace. Run `codex plugin add lehari-seo@lehari-tools` to install the new version and check the installed version with `codex plugin list --marketplace lehari-tools`. Start a new conversation after updating.

## Try it

### Audit a real site

> Use $lehari-seo on this website repo. The goal is more qualified inquiries from English search traffic. Audit the landing and service pages using the files and evidence available here. Give me the three highest-priority fixes and what you would test. Implement the smallest confirmed issue if it can be tested locally.

### Turn Search Console into work

> Use $google-search-console on my query-page CSV. Identify striking-distance opportunities for our service pages. Show the underlying clicks, impressions, position, date range and assumptions. Flag pages that need live inspection.

### Build or repair an offer page

> Use $seo-offer-fit on this service landing page and the listed queries. Show which visitors are most likely to need the service, where the promise or proof falls short, and the smallest change worth testing.

### Compare different markets

> Use $seo-localization on the English and Chinese versions of these five routes. Produce a locale matrix, check the rendered canonical and hreflang, and explain what you would verify on staging.

### Run a full audit or check a release

> Use $seo-site-audit to check our templates using the rendered HTML, public sitemap and performance export. Keep confirmed defects separate from untested checks. Show me what to fix first and how to verify it.

> Use $seo-drift on these before-and-after captures from our release. Flag changed HTTP, robots, canonical, hreflang, and schema signals first.

## All 46 skills

### Technical SEO, search research, and distribution

| Skill | Use it for | Output |
| --- | --- | --- |
| [`ahrefs-research`](plugins/lehari-seo/skills/ahrefs-research/SKILL.md) | Use supplied or authorized Ahrefs data to find competitor gaps, vetted backlinks, community topic clues, or insertion targets. | A competitor gap map, link shortlist, or content specs. |
| [`ai-seo-report`](plugins/lehari-seo/skills/ai-seo-report/SKILL.md) | Turn AI visibility tracking results into a sourced report on prompt coverage, mentions, and citation gaps. | A dated visibility brief with prompt-level evidence. |
| [`aiseotracker`](plugins/lehari-seo/skills/aiseotracker/SKILL.md) | Connect an authorized AI SEO Tracker project or interpret its existing exports. | A project snapshot and a clear next action. |
| [`awesome-tools`](plugins/lehari-seo/skills/awesome-tools/SKILL.md) | Prepare and validate an Awesome Tools directory listing using the provider's permitted form or API. | A checked listing payload or an approved submission result. |
| [`blitz-seo`](plugins/lehari-seo/skills/blitz-seo/SKILL.md) | Plan or perform a bounded 30-day SEO sprint for one commercial page and target query. | A page-specific 30-day plan, measurement setup, and scoped fixes. |
| [`block-ai-scrapers`](plugins/lehari-seo/skills/block-ai-scrapers/SKILL.md) | Configure bot access on a site you control, keeping search access and private-resource protection explicit. | A scoped access policy, config diff, and staging verification. |
| [`blog-refresher`](plugins/lehari-seo/skills/blog-refresher/SKILL.md) | Refresh a stale or declining article using search intent, page performance, and a competitor gap audit. | A refresh brief or revised draft with a measurement baseline. |
| [`content-coverage`](plugins/lehari-seo/skills/content-coverage/SKILL.md) | Turn question or AI-prompt coverage gaps into a deduplicated editorial batch. | A mapped content plan and approval-ready brief. |
| [`dataforseo-serp`](plugins/lehari-seo/skills/dataforseo-serp/SKILL.md) | Cluster keywords and analyze search results, CPC, or AI citations using authorized DataForSEO results or exports. | Keyword clusters, citation sources, or a SERP-based opportunity map. |
| [`directory-submissions`](plugins/lehari-seo/skills/directory-submissions/SKILL.md) | Prepare an eligibility-checked launch and directory submission plan for a product or tool. | A product manifest, ranked destinations, and submission tracker. |
| [`domain-migration`](plugins/lehari-seo/skills/domain-migration/SKILL.md) | Prepare and verify a domain, subdomain, or route migration with explicit redirects, canonical URLs, and monitoring. | A one-to-one redirect map, verification report, and cutover checklist. |
| [`google-search-console`](plugins/lehari-seo/skills/google-search-console/SKILL.md) | Use Search Console or an export to find striking-distance pages, CTR leaks, cannibalization, and index issues. | A ranked opportunity list or indexability diagnosis with evidence. |
| [`honest-link-outreach`](plugins/lehari-seo/skills/honest-link-outreach/SKILL.md) | Build relationship-specific link outreach drafts for relevant placements. | A curated prospect table and send-ready drafts for approval. |
| [`internal-linking`](plugins/lehari-seo/skills/internal-linking/SKILL.md) | Find orphaned and weakly linked pages, then add contextual links or content hubs. | A link map, relevant diffs, and verified target routes. |
| [`linkdr`](plugins/lehari-seo/skills/linkdr/SKILL.md) | Evaluate a LinkDR link-building proposal or use configured read-only Search Console tools. | A costed options memo, campaign draft, or authorized GSC analysis. |
| [`on-page`](plugins/lehari-seo/skills/on-page/SKILL.md) | Audit a target page's indexability, metadata, headings, structure, and evidence, then implement scoped fixes. | A prioritized audit or tested page diff. |
| [`proof-kb`](plugins/lehari-seo/skills/proof-kb/SKILL.md) | Build first-party proof cards and update factual claims consistently across a site's content. | An evidence knowledge base and traceable content updates. |
| [`reddit-serp`](plugins/lehari-seo/skills/reddit-serp/SKILL.md) | Find relevant Reddit threads surfaced in search and draft contributions that respect subreddit rules. | A ranked opportunity queue and individual draft replies. |
| [`seo-autopilot`](plugins/lehari-seo/skills/seo-autopilot/SKILL.md) | Run one review cycle of an SEO maintenance workflow, track prior insights, and surface the highest-value next work. | A dated status note, prioritized work and optional scoped diffs. |
| [`seo-roast`](plugins/lehari-seo/skills/seo-roast/SKILL.md) | Triage high-impact technical, content, and conversion issues using code, rendered pages, and performance evidence. | A severity-ordered roadmap, evidence and focused fixes. |
| [`seo-title-optimization`](plugins/lehari-seo/skills/seo-title-optimization/SKILL.md) | Rewrite title tags and align titles and H1s for a page or a controlled batch. | A before/after title matrix or tested template edits. |
| [`vs-and-alternatives`](plugins/lehari-seo/skills/vs-and-alternatives/SKILL.md) | Build evidence-led competitor comparisons and alternatives pages for buyers considering a switch. | An honest comparison draft, source table and internal-link plan. |

### Editorial, visuals, and video

| Skill | Use it for | Output |
| --- | --- | --- |
| [`intro`](plugins/lehari-seo/skills/intro/SKILL.md) | Write a concise blog intro that matches the likely reader intent and previews the article's payoff. | An intro with optional alternatives and a quick intent check. |
| [`scribiz`](plugins/lehari-seo/skills/scribiz/SKILL.md) | Extract a transcript, visible text, chapters, or subtitle files from audio and video using Scribiz or an available equivalent. | A time-coded transcript, subtitle file, or content brief. |
| [`seo-blog-images`](plugins/lehari-seo/skills/seo-blog-images/SKILL.md) | Plan and produce blog artwork, OG covers, and evidence images; wire them into a site's existing publishing pipeline. | A visual plan, optimized assets, and page diffs. |
| [`unslop-seo`](plugins/lehari-seo/skills/unslop-seo/SKILL.md) | Edit generic SEO copy into specific, evidence-led, answer-first content for readers and AI citations. | Edited pages and an evidence-gap list. |
| [`youtube-seo`](plugins/lehari-seo/skills/youtube-seo/SKILL.md) | Turn a transcript or demonstration into a YouTube search package with titles, chapters, captions, and a web embed. | A YouTube publishing draft, social copy, and a validated embed plan. |

### Copywriting and customer research

| Skill | Use it for | Output |
| --- | --- | --- |
| [`blitz-copy`](plugins/lehari-seo/skills/blitz-copy/SKILL.md) | Rewrite hooks, hero copy, outreach drafts, or SERP titles around a specific payoff and credible proof. | Copy alternatives with rationale and proof requirements. |
| [`understand-customers`](plugins/lehari-seo/skills/understand-customers/SKILL.md) | Turn customer interviews, sales notes, reviews, and search phrasing into a buyer research brief. | A sourced buyer brief and interview questions. |

### Marketing and syndication

| Skill | Use it for | Output |
| --- | --- | --- |
| [`customer-journey`](plugins/lehari-seo/skills/customer-journey/SKILL.md) | Map demand and buyer questions across awareness stages, Google search, AI answers, and social discovery. | A journey map with content gaps and suggested next steps. |
| [`diff-marketing`](plugins/lehari-seo/skills/diff-marketing/SKILL.md) | Turn shipped commits or pull requests into accurate customer-facing launch material. | Draft release notes, posts, emails, and edit-ready content ideas. |
| [`parasite-and-pr`](plugins/lehari-seo/skills/parasite-and-pr/SKILL.md) | Draft earned-media and syndication assets for third-party sites with attribution, privacy, and canonical checks. | A publish-ready distribution bundle, outreach drafts and channel checklist. |

### LeHari workflows

| Skill | Use it for | Output |
| --- | --- | --- |
| [`lehari-seo`](plugins/lehari-seo/skills/lehari-seo/SKILL.md) | Orchestrate a website SEO task and select the next tested change. | A scoped roadmap or tested repo diff. |
| [`seo-offer-fit`](plugins/lehari-seo/skills/seo-offer-fit/SKILL.md) | Match a commercial page to search intent, buying stage, proof and scope. | A page offer card, proposed copy and a conversion test. |
| [`seo-lead-funnel`](plugins/lehari-seo/skills/seo-lead-funnel/SKILL.md) | Build the next action from a search landing page and check lead quality. | A funnel brief, CTA, measurement plan and sample metrics. |
| [`seo-localization`](plugins/lehari-seo/skills/seo-localization/SKILL.md) | Localize search intent and verify multilingual routes and conversion paths. | A locale matrix, prioritized briefs and validation evidence. |

### Site audit, commerce, and monitoring

| Skill | Use it for | Output |
| --- | --- | --- |
| [`seo-site-audit`](plugins/lehari-seo/skills/seo-site-audit/SKILL.md) | Audit a website across crawlability, content, schema, performance, and discovery. Use for a multi-page or multi-template site audit, shared report, or specialist SEO review. | A prioritized site audit with coverage, verified findings, and a validation plan. |
| [`seo-structured-data`](plugins/lehari-seo/skills/seo-structured-data/SKILL.md) | Inspect or generate truthful JSON-LD and validate Schema.org and search-feature requirements. Use for schema, structured data, rich results, JSON-LD, entities, products, articles, or breadcrumbs. | A schema findings table and verified patch or template recommendations. |
| [`seo-sitemap-audit`](plugins/lehari-seo/skills/seo-sitemap-audit/SKILL.md) | Audit or generate XML sitemaps for an authorized site. Use for sitemap indexes, coverage, lastmod, canonical inventory, news or image sitemaps, and stale or excluded sitemap URLs. | A coverage and mismatch report, or tested sitemap generator changes. |
| [`seo-performance`](plugins/lehari-seo/skills/seo-performance/SKILL.md) | Analyze slow or unstable pages with Core Web Vitals, Lighthouse, CrUX, or other authorized performance evidence. Use for LCP, INP, CLS, mobile performance, and template-level regressions. | A measured performance diagnosis and a small verification plan. |
| [`seo-local-search`](plugins/lehari-seo/skills/seo-local-search/SKILL.md) | Audit local search, Google Business Profile signals, location pages, and Maps evidence. Use for a local service business, storefront, reviews, business listings, or geography-dependent ranking. | A location-specific local search audit and priority actions. |
| [`seo-commerce`](plugins/lehari-seo/skills/seo-commerce/SKILL.md) | Audit product, category and variant discovery across e-commerce sites. Use for Shopify SEO, product schema, Merchant Center alignment, out-of-stock routes, and faceted catalog navigation. | A product and collection audit with a validated set of fixes. |
| [`seo-drift`](plugins/lehari-seo/skills/seo-drift/SKILL.md) | Compare SEO-critical properties before and after a release or migration. Use for canonical, robots, hreflang, title, headings or schema drift and regression baselines. | A comparable before-and-after evidence report with rollback checks. |
| [`seo-agent-readiness`](plugins/lehari-seo/skills/seo-agent-readiness/SKILL.md) | Review accessibility and machine-readable actions for agentic browsing. Use for WebMCP, agent-friendly forms, Lighthouse Agentic Browsing, or llms.txt discovery and content access. | An evidence table for browsing, form, and experimental tool readiness. |
| [`seo-programmatic`](plugins/lehari-seo/skills/seo-programmatic/SKILL.md) | Plan a maintainable programmatic SEO template or evaluate generated pages before indexing. Use for large route sets, location pages, product templates, and scaled content quality gates. | A dataset-to-template plan with a controlled pilot and measurable quality gates. |
| [`seo-content-brief`](plugins/lehari-seo/skills/seo-content-brief/SKILL.md) | Build a single page or article brief from search intent, existing URLs, customer questions, and approved evidence. Use for editorial briefs and review before drafting. | A brief with a page purpose, outline, source plan, and acceptance criteria. |

## Specialist review roles

The site audit skill includes [portable briefs](plugins/lehari-seo/skills/seo-site-audit/references/audit-reviews.md) for technical, content, schema, performance, local/commerce, and browser-agent readiness reviews. Run the relevant reviews sequentially or request parallel review in a Codex environment that supports it.

The [native project profiles](.codex/agents/) are optional named Codex subagents. Open the repo as a trusted project to use its profiles there. To use the names across projects, copy just the six TOML files into your Codex `agents/` directory. Review roles in the plugin are available through `$seo-site-audit` without this extra setup. [Codex custom agent configuration](https://learn.chatgpt.com/docs/agent-configuration/subagents)

## Local helpers

The helpers run from the target project with ordinary local tools. Refer to the full plugin path when the source package is elsewhere. Use approved staging or live origins for the redirect check.

```bash
TOOLS=plugins/lehari-seo/skills

python3 "$TOOLS/google-search-console/scripts/seo-opportunities.py" \
  docs/examples/search-query-pages.csv --target-ctr 0.05

SITE=https://example.com node "$TOOLS/internal-linking/scripts/internal-link-graph.mjs"

bash "$TOOLS/domain-migration/scripts/verify-redirects.sh" seo/redirect-map.csv

python3 "$TOOLS/seo-site-audit/scripts/page-signals.py" inspect \
  /path/to/rendered.html --url https://example.com/service --status 200

python3 "$TOOLS/seo-site-audit/scripts/page-signals.py" compare before.json after.json
```

Search Console opportunity estimates are scenarios. Use an authorized CSV with query and page in the same data rows and a single comparable time, device, and market slice. The example CSV is synthetic. The graph script works with common filesystem routes and literal links. Compare its output with the built site for custom router rules.

## Verification

Run the automated checks with Python 3.11+. Node.js and Bash are used for the relevant helper tests.

```bash
python3 -B -m unittest discover -s tests -p 'test_*.py'
```

The suite checks package discovery metadata, complete upstream coverage, linked skill resources, native and compatibility manifests, the export ranker, redirect behavior, an internal link graph, and staged HTML drift. Live provider checks depend on accounts, property access and data that the site owner supplies.

## Credits

LeHari SEO is maintained by Haris Memić (LeHari). The 32 adapted workflows are based on [Ilias Ism’s seo-skills](https://github.com/Illyism/seo-skills). See the [MIT license](LICENSE) and [pinned upstream inventory](docs/upstream-inventory.json).

The 1.1 update adapts relevant ideas from [Daniel Agrici’s Claude SEO](https://github.com/AgriciDaniel/claude-seo). The [comparison and source notes](docs/claude-seo-review.md) show which workflows and reviewer roles were added or consolidated.

The offer and lead workflows apply general ideas from Alex Hormozi’s *$100M Offers* and *$100M Leads* in original SEO examples. [Official book and course information](https://www.acquisition.com/books)
