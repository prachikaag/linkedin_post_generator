#!/usr/bin/env python3
"""
run_pipeline.py — LinkedIn Post Generator pipeline launcher.

Usage:
  python run_pipeline.py                   # generate 2 posts (default)
  python run_pipeline.py --posts 3         # generate 3 posts
  python run_pipeline.py --dry-run         # fetch and rank news only
  python run_pipeline.py --posts 1 --articles 8

Requires: Claude Code CLI ("claude" on PATH)
"""

import subprocess
import sys
import argparse
import os


def build_prompt(max_posts: int, dry_run: bool, articles_per_cluster: int) -> str:
    if dry_run:
        return (
            "Run the LinkedIn Post Generator pipeline in dry-run mode — "
            "fetch and rank news only, do not generate posts."
        )
    return (
        f"Run the LinkedIn Post Generator pipeline. "
        f"Generate {max_posts} post{'s' if max_posts != 1 else ''}. "
        f"Use {articles_per_cluster} articles per cluster."
    )


def main():
    parser = argparse.ArgumentParser(
        description="Run the LinkedIn Post Generator pipeline via Claude Code.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "--posts", "-p",
        type=int,
        default=2,
        metavar="N",
        help="Number of posts to generate (default: 2)",
    )
    parser.add_argument(
        "--articles", "-a",
        type=int,
        default=6,
        metavar="N",
        help="Articles per post cluster (default: 6)",
    )
    parser.add_argument(
        "--dry-run", "-d",
        action="store_true",
        help="Fetch and rank news only — skip post generation",
    )
    args = parser.parse_args()

    project_dir = os.path.dirname(os.path.abspath(__file__))
    orchestrator = os.path.join(project_dir, "orchestrator.md")
    if not os.path.exists(orchestrator):
        print(f"Error: orchestrator.md not found at {orchestrator}", file=sys.stderr)
        sys.exit(1)

    prompt = build_prompt(args.posts, args.dry_run, args.articles)
    print(f"▶  {prompt}")
    print("─" * 60)

    result = subprocess.run(
        ["claude", "--print", "--dangerously-skip-permissions", prompt],
        cwd=project_dir,
    )

    sys.exit(result.returncode)


if __name__ == "__main__":
    main()
