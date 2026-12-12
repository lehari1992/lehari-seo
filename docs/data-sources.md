# Data and optional providers

Start with the data and tools available in the target project. For each finding, record how it was observed. A quote from a competitor, a vendor estimate, a user-supplied claim, and a verified property metric have different meanings.

| Workflow | Strongest input | Useful fallback |
| --- | --- | --- |
| Technical, on-page, internal links, migration | Repository and a rendered crawl or approved staging site | Existing HTML or route export with a clearly scoped code audit |
| Search Console analytics | Authorized `query` and `page` dimensions, with dates and market filters | User-provided CSV for opportunity and comparison work |
| Index, sitemaps, canonical chosen by Google | Matching authorized Search Console inspection or sitemap data | Check served robots, sitemap, headers and canonical with an explicitly provisional conclusion |
| Ahrefs competitor and backlink research | Authorized Ahrefs MCP or API plus a current unit budget | User export, publicly visible site/links and clear metric gaps |
| DataForSEO keyword and SERP workflows | Authorized dated SERP export with country, language, device and engine | Manual observations or user exports with the same dimensions |
| AI visibility and coverage | Authorized AI SEO Tracker project or a supplied scan | A small reproducible manual sample with prompt, engine, region and date |
| Media transcription | Supplied transcript, captions, or authorized media processing | An outline from available captions with timing or visual gaps called out |
| Listings and earned promotion | Provider's current terms and the user's approved product facts | A local reviewable submission, editorial pitch or publication draft |

## Optional integrations

The plugin includes skills and local helpers. Add provider services only when a workflow needs access and the account owner has approved it. Get endpoint, permissions, cost and data terms from the official provider at setup time. Use its supported sign-in and store secrets outside script arguments, skill files, exports, and version control. Check the selected account, domain, scope and locale before querying.

- [Google Search Console API](https://developers.google.com/webmaster-tools). The optional [LinkDR connection](https://linkdr.com/gsc) is a third-party processor and requires separate authorization.
- [Ahrefs API documentation](https://docs.ahrefs.com/) and [DataForSEO documentation](https://docs.dataforseo.com/).
- [AI SEO Tracker docs](https://aiseotracker.com/docs) and [Scribiz docs](https://scribiz.com/docs).
- [Google Search spam policies](https://developers.google.com/search/docs/essentials/spam-policies) and [link qualification](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).

Use the repository's regular branch, preview, and review process for source edits. Verify schemas, crawl behavior and target response independently from provider reports. Schedule recurring tasks and post or send public material through the relevant approved workflow after reviewing the destination and content.
