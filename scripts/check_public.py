#!/usr/bin/env python3
"""Fail unless every GitHub repository #news links to is public.

Collects links from posts, pages and _data/areas.yml:
  https://github.com/<owner>/<repo>/...
  https://<owner>.github.io/<repo>/...   (GitHub Pages of <owner>/<repo>)
and asks the GitHub API for each repository. A repository that is private,
internal, missing or not readable fails the check. Pages sites of user or
organisation roots (https://<owner>.github.io/) map to <owner>/<owner>.github.io.

Needs network access; uses GITHUB_TOKEN or GH_TOKEN when set.
"""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"https://(?:github\.com/([A-Za-z0-9-]+)/([A-Za-z0-9._-]+)"
                  r"|([A-Za-z0-9-]+)\.github\.io(?:/([A-Za-z0-9._-]+))?)")
# The #news site itself is checked through its repository like any other.
SKIP_OWNERS = {"orgs", "users", "topics", "settings"}


def repos() -> dict[tuple[str, str], set[str]]:
    found: dict[tuple[str, str], set[str]] = {}
    files = [p for p in ROOT.rglob("*") if p.is_file() and p.suffix in {".qmd", ".md", ".yml", ".yaml"}
             and not {"docs", ".quarto", ".git", "_freeze"} & set(p.relative_to(ROOT).parts)]
    for f in files:
        for m in LINK.finditer(f.read_text(encoding="utf-8")):
            if m.group(1):
                owner, repo = m.group(1), m.group(2)
            else:
                owner, repo = m.group(3), m.group(4) or f"{m.group(3)}.github.io"
            repo = re.sub(r"\.git$", "", repo).split("#")[0]
            if owner.lower() in SKIP_OWNERS or not repo:
                continue
            found.setdefault((owner, repo), set()).add(str(f.relative_to(ROOT)))
    return found


def visibility(owner: str, repo: str) -> str:
    req = urllib.request.Request(f"https://api.github.com/repos/{owner}/{repo}",
                                 headers={"Accept": "application/vnd.github+json",
                                          "User-Agent": "cttir-news-check"})
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.load(r)
    except urllib.error.HTTPError as exc:
        return f"unreadable ({exc.code})"
    if data.get("private") or data.get("visibility") != "public":
        return data.get("visibility") or "private"
    return "public"


def main() -> int:
    bad = []
    found = repos()
    for (owner, repo), where in sorted(found.items()):
        state = visibility(owner, repo)
        if state != "public":
            bad.append(f"{owner}/{repo}: {state} (linked from {', '.join(sorted(where))})")
    if bad:
        print("Only public repositories may be presented on #news:", *bad, sep="\n  ", file=sys.stderr)
        return 1
    print(f"public repositories OK: {len(found)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
