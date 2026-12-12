---
name: domain-migration
description: "Prepare and verify a domain, subdomain, or route migration with explicit redirects, canonical URLs, and monitoring."
---

# Domain Migration

Inventory old URLs and prioritize high-value routes. Map final matches and plan orphan handling. Validate paths, redirects, canonicals, sitemap and alternate locales. Propose a rollout and rollback checkpoint.

**Deliverable.** A one-to-one redirect map, verification report, and cutover checklist.


Use [the local verifier](scripts/verify-redirects.sh) with a two-column CSV whose first row is `old_url,new_url`. The verifier checks temporary versus permanent redirects, the hop limit, exact final destination and final HTTP status. Run against approved origins during staging or cutover.

Read [the detailed playbook](references/playbook.md) for templates, examples and decision steps. Apply the current project scope, evidence requirements, and supported Codex tools when the playbook mentions another client or example setup.
