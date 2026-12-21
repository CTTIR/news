#!/usr/bin/env python3
"""Turn a reviewed screening draft into a Development post.

The weekday screening on the VPS commits drafts (draft: true) to a folder
outside the rendered site. Nothing is published automatically: after
reading a draft, run

    python tools/promote.py <draft.md> --area "Spectral imaging" [--package hyperloom ...]

which writes posts/<date>-<slug>/index.qmd with the development link, the
related tutorial or chapter and a short description to edit. Then edit the
post, run `python scripts/check_posts.py` and `python scripts/check_public.py`,
and commit. Remove the draft in the same commit.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

import yaml

ROOT = Path(__file__).resolve().parent.parent


def safe_url(value: str) -> str | None:
    """Accept only plain https URLs with a host and no markup characters."""
    if re.search(r"[\s<>\"'`\\]", value):
        return None
    parts = urlsplit(value)
    return value if parts.scheme == "https" and parts.netloc else None


def plain(value: str) -> str:
    """Neutralise Markdown, HTML and shortcode syntax in draft text."""
    value = re.sub(r"[<>{}`\\]", "", value)
    return re.sub(r"([\[\]*_#|!$~^])", r"\\\1", value)


def section(text: str, heading: str) -> str:
    m = re.search(rf"^## {re.escape(heading)}\n\n(.*?)(?=\n## |\Z)", text, re.S | re.M)
    return " ".join(m.group(1).split()) if m else ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("draft", type=Path)
    ap.add_argument("--area", action="append", required=True)
    ap.add_argument("--package", action="append", default=[])
    args = ap.parse_args()

    text = args.draft.read_text(encoding="utf-8")
    fm = yaml.safe_load(text[4:].split("\n---", 1)[0])
    links = {}
    for title, url in re.findall(r"^- \[([^\]]+)\]\((https://[^)]+)\)", text, re.M):
        if not safe_url(url):
            print(f"rejected link: {url!r}", file=sys.stderr)
            return 1
        links[plain(title)] = url
    dev = links.get("New development")
    related = {k: v for k, v in links.items() if k != "New development"}
    if not dev or not related:
        print("draft lacks the development or related link", file=sys.stderr)
        return 1
    reg = yaml.safe_load((ROOT / "_data/areas.yml").read_text(encoding="utf-8"))
    pkg_url = {p: u for a in reg["areas"] for p, u in a["packages"].items()}
    date = str(fm["date"])
    slug = re.sub(r"[^a-z0-9]+", "-", str(fm["title"]).lower()).strip("-")[:60]
    out = ROOT / "posts" / f"{date}-{slug}" / "index.qmd"
    if out.exists():
        print(f"{out} exists", file=sys.stderr)
        return 1
    adds = plain(section(text, "What the new work adds"))
    post = {
        "title": plain(str(fm["title"])),
        "description": adds[:300],
        "date": date,
        "author": "R. Heller",
        "categories": ["Development", *args.area, *args.package],
        "source-url": dev,
        "related": [{"title": k, "url": v} for k, v in related.items()]
                   + [{"title": f"{p} (package)", "url": pkg_url[p]} for p in args.package],
    }
    body = [
        f"::: {{.development-source}}\n**Source:** <{dev}>\n:::\n",
        "## What is new\n\n" + adds + "\n",
        "## Relation to the CTTIR suite\n\n" + plain(section(text, "Learning question")) + "\n",
        "## Explore in the suite\n",
        *[f"- [{k}]({v})" for k, v in related.items()],
        *[f"- [{p}]({pkg_url[p]}) — package documentation" for p in args.package],
        "\n::: {.post-note}\nSummary written from the published source. Check the original before citing its results.\n:::\n",
    ]
    out.parent.mkdir(parents=True)
    out.write_text("---\n" + yaml.safe_dump(post, sort_keys=False, allow_unicode=True, width=1000)
                   + "---\n\n" + "\n".join(body), encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)}; edit it before committing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
