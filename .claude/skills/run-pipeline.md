---
description: Run the LinkedIn Post Generator pipeline — fetches AI news, finds trending keywords, and generates LinkedIn post drafts. Pass optional parameters like "Generate 3 posts", "dry-run mode", or "Use 8 articles per cluster".
---

Read and execute `orchestrator.md` as your complete set of instructions.

Before starting, check the user's message for any override parameters:
- A number after "Generate" sets MAX_POSTS (e.g. "Generate 3 posts" → MAX_POSTS = 3)
- "dry-run" or "dry-run mode" sets DRY_RUN = true (fetch and rank news only, skip post generation)
- A number after "articles per cluster" sets SOURCE_POOL_SIZE (e.g. "8 articles per cluster" → SOURCE_POOL_SIZE = 8)

Pass these parameters to the orchestrator as its initial configuration, then follow every step in orchestrator.md exactly.
