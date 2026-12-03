# LinkedIn Post Generator

## Quick Start

To generate LinkedIn posts from today's AI news, say:

```
Run the LinkedIn Post Generator pipeline.
```

The orchestrator in `orchestrator.md` runs the full pipeline automatically.

## Common Commands

**Generate 2 posts (default):**
```
Run the LinkedIn Post Generator pipeline.
```

**Generate more posts:**
```
Run the LinkedIn Post Generator pipeline. Generate 3 posts. Use 6 articles per cluster.
```

**Dry run (fetch news only, don't write posts):**
```
Run the pipeline in dry-run mode.
```

## Configuration Files

Edit these to customise what gets tracked and how posts are written:

| File | What it controls |
|------|-----------------|
| `config/brand_kit.yaml` | Your name, voice, tone, writing rules, hashtags |
| `config/topics.yaml` | AI companies, keywords, and freshness settings |
| `config/sources.yaml` | RSS feeds and news sources |

## Environment Setup

Copy `.env.example` to `.env` and set your keys:
- `NOTION_PAGE_ID` — push drafts to your Notion page (optional)
- `NEWSAPI_KEY` — extra news coverage beyond RSS (optional)

## Posts

Generated drafts land in `posts/` as `.md` files with YAML frontmatter.
Change `status: draft` → `status: published` to track what has gone live.
