---
name: seo-performance
description: "Analyze slow or unstable pages with Core Web Vitals, Lighthouse, CrUX, or other authorized performance evidence. Use for LCP, INP, CLS, mobile performance, and template-level regressions."
---

# Search performance and Core Web Vitals

Collect URL, device, network or test preset, source, dates, and whether metrics are URL-level, origin-level or lab. Prefer field data for observed real-user distributions. Use comparable lab runs to diagnose and verify changes, record variability, and label a local run or one snapshot clearly.

- Report LCP, INP, and CLS independently. At the 75th percentile, the published good field thresholds are LCP at most 2.5 seconds, INP at most 200 milliseconds and CLS at most 0.1. If field data is missing, record missing coverage. TBT is a diagnostic lab metric and cannot establish field INP.
- Use LCP phase timings and the actual element to distinguish server delay, render-blocking CSS, discovery, resource transfer, and rendering delay. Inspect a trace before preloading or prioritizing an asset. Check delayed interactions and long work for INP, and layout-shift attribution and media slots for CLS.
- Compare template samples and device sizes. Propose the smallest change tied to an observed cause. Measure comparable runs, record functional and visual checks, and recheck field data on the proper time window when it becomes available.

Deliver a source-and-scope metric table, trace or artifact references, a prioritized fix, and how to reproduce it. [Core Web Vitals](https://web.dev/articles/vitals) · [CrUX methodology](https://developer.chrome.com/docs/crux/methodology)
