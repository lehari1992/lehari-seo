# Site audit report template

Start with a short verdict anchored to the user's target audience and business outcome.

| Coverage | Source and date | Sample | Confidence or limit |
| --- | --- | --- | --- |
| Technical and sitemap | Rendered artifacts, routes, HTTP, sitemap | Pages and templates sampled | Indexing data may be unavailable |
| Content and search intent | Page content, approved evidence, query data | Locale or segment | Separate repeated findings |
| Schema | JSON-LD or other observed format | Entity and template types | Eligibility is separate from appearance |
| Performance | CrUX/analytics or lab artifact | URL or origin, device and period | Keep field and lab separate |
| Local, commerce or agent access | Approved profile, feed or browser sample | Relevant scope only | Mark skipped checks |

| Priority | Finding | Evidence ID and URL or path | Status | Proposed change | How to verify |
| --- | --- | --- | --- | --- | --- |
| 1 | Describe the root cause | A1 | Confirmed | Smallest useful fix | Reproduce before and after |

Use severity and coverage rather than a global numeric grade. Group repeated template defects under the same finding and name the affected pages. State which work was applied, tested, or proposed. End with a short next step and who owns it if an owner is known.
