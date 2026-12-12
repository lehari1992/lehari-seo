---
name: internal-linking
description: "Find orphaned and weakly linked pages, then add contextual links or content hubs."
---

# Internal Linking

Build a repo link inventory and resolve actual routes. Confirm relevance and likely user next step before changing anchors. Compare contextual inbound counts with a before/after crawl or source scan.

**Deliverable.** A link map, relevant diffs, and verified target routes.


Run [the local graph](scripts/internal-link-graph.mjs) from the target repo root. Set `SITE` to the site's origin to include same-site absolute links. Check sample routes on frameworks with custom route generation.

Read [the detailed playbook](references/playbook.md) for templates, examples and decision steps. Apply the current project scope, evidence requirements, and supported Codex tools when the playbook mentions another client or example setup.
