---
name: seo-drift
description: "Compare SEO-critical properties before and after a release or migration. Use for canonical, robots, hreflang, title, headings or schema drift and regression baselines."
---

# SEO regression and drift

Use a known baseline and a current capture of the same page identity and scope. Check URL, device, locale, build, render mode, capture date and expected intentional changes. Keep potentially private data in the target team's approved workspace. A Git diff identifies possible changes. A served snapshot shows observed behavior.

1. Capture important templates with the shared local inspector at `../seo-site-audit/scripts/page-signals.py`. Supply HTTP observations where available. Run its `compare` command for the same URL. Pair distinct old and new URLs manually using the approved migration mapping.
2. Flag indexability, canonical, HTTP, and alternate-language changes first. Evaluate title, headings, links, schema types by expected behavior. New JSON-LD parse errors are concrete markup defects. Confirm changed signals against the actual route before declaring a regression.
3. If an expected value is unavailable, label it missing. Identify whether the baseline or current capture is unsuitable, and preserve the original report when rechecking. Compare field metrics separately using comparable data windows.
4. Return before/after values, URLs, evidence dates, whether the difference was intended, fix or rollback owner, and a recheck plan. Use the existing deployment process for remediation.

See the [capture recipe](references/capture-recipe.md) for commands and scope.
