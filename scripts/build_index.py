#!/usr/bin/env python3
"""Write docs/news.json, the list of all posts read by the CTTIR website.

Each item: title, url (absolute), date, summary (the post description),
type and tags (post categories). Items are sorted newest first.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://cttir.github.io/news/"


def main() -> int:
    sys.path.insert(0, str(ROOT / "scripts"))
    from check_posts import front_matter  # noqa: PLC0415

    reg = yaml.safe_load((ROOT / "_data/areas.yml").read_text(encoding="utf-8"))
    types = {t["label"] for t in reg["types"]}
    out_dir = ROOT / os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "docs")
    items = []
    for post in ROOT.glob("posts/*/index.qmd"):
        fm = front_matter(post)
        if fm.get("draft"):
            continue
        cats = [str(c) for c in fm.get("categories") or []]
        items.append({
            "title": fm["title"],
            "url": f"{SITE}posts/{post.parent.name}/",
            "date": str(fm["date"]),
            "summary": " ".join(str(fm["description"]).split()),
            "type": next((c for c in cats if c in types), ""),
            "tags": cats,
        })
    items.sort(key=lambda i: (i["date"], i["title"]), reverse=True)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "news.json").write_text(
        json.dumps({"source": SITE, "items": items}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")
    print(f"news.json: {len(items)} items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
