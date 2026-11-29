# LinkedIn Post Generator

An AI-powered pipeline that fetches trending AI news, tracks what's buzzing, and writes research-backed LinkedIn draft posts. Runs entirely through Claude agents — no traditional code required.

## Quick Start

Tell Claude any of these:

```
Run the LinkedIn Post Generator pipeline.
```
```
/run-pipeline
```
```
Run the pipeline. Generate 3 posts.
```
```
Run the pipeline in dry-run mode.
```

## Architecture

```
orchestrator.md  (master pipeline — run this)
├── .claude/agents/news-gatherer.md      → fetches + scores RSS articles
├── .claude/agents/trending-tracker.md   → finds trending AI keyword phrases
├── .claude/agents/post-generator.md     → writes + saves LinkedIn drafts
├── .claude/agents/post-reviewer.md      → reads + presents saved drafts
└── .claude/agents/notion-publisher.md   → pushes drafts to Notion (optional)
```

## Edit These Files to Customise

| File | Purpose |
|------|---------|
| `config/brand_kit.yaml` | **Start here.** Your name, title, tone of voice, writing style, hashtag rules. |
| `config/topics.yaml` | Companies to track (OpenAI, Anthropic, etc.) and topic categories with keyword weights. |
| `config/sources.yaml` | RSS feeds and news sources. Add or disable sources without deleting them. |

## Generated Posts

Posts land in `posts/` as markdown files with YAML frontmatter.
Change `status: draft` to `status: published` to track what's live.

To review all saved drafts, say:
```
Review my saved LinkedIn post drafts.
```

## Environment Variables

Copy `.env.example` → `.env` and fill in:
- `NOTION_PAGE_ID` — push drafts to a Notion page (optional)
- `NEWSAPI_KEY` — extra news coverage beyond RSS feeds (optional)

## Pipeline Parameters

| Parameter | Default | Override with |
|-----------|---------|--------------|
| Posts to generate | 2 | "Generate N posts" |
| Articles per cluster | 6 | "Use N articles per cluster" |
| Dry run | false | "dry-run mode" |
