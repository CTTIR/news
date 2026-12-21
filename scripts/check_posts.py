#!/usr/bin/env python3
"""Validate post front matter against _data/areas.yml.

Every post lives in posts/<YYYY-MM-DD>-<slug>/index.qmd and needs:
  title, date (YYYY-MM-DD, matching the folder), description (the short
  summary shown in lists and on the CTTIR website, at most 320 characters)
  and categories with exactly one post type label, at least one area label
  and only known package names or CTTIR news kinds besides.
Development posts also need `source-url` (the development itself) and
`related` (at least one CTTIR tutorial, book or package page).
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content_rules import blocked_terms  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing front matter")
    return yaml.safe_load(text[4:].split("\n---", 1)[0]) or {}


def main() -> int:
    reg = yaml.safe_load((ROOT / "_data/areas.yml").read_text(encoding="utf-8"))
    types = {t["label"]: t["id"] for t in reg["types"]}
    areas = {a["label"] for a in reg["areas"]}
    packages = {p for a in reg["areas"] for p in a["packages"]}
    kinds = set(reg.get("kinds", []))
    errors = []
    posts = sorted(ROOT.glob("posts/*/index.qmd"))
    for post in posts:
        rel = post.relative_to(ROOT)
        try:
            fm = front_matter(post)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{rel}: {exc}")
            continue
        m = re.fullmatch(r"(\d{4}-\d\d-\d\d)-[a-z0-9-]+", post.parent.name)
        if not m:
            errors.append(f"{rel}: folder must be YYYY-MM-DD-slug")
        elif str(fm.get("date")) != m.group(1):
            errors.append(f"{rel}: date {fm.get('date')} differs from folder date")
        for key in ("title", "description"):
            if not str(fm.get(key) or "").strip():
                errors.append(f"{rel}: missing {key}")
        if len(str(fm.get("description") or "")) > 320:
            errors.append(f"{rel}: description longer than 320 characters")
        cats = fm.get("categories") or []
        found = [c for c in cats if c in types]
        if len(found) != 1:
            errors.append(f"{rel}: needs exactly one type of {sorted(types)}")
        if not any(c in areas for c in cats):
            errors.append(f"{rel}: needs at least one area of {sorted(areas)}")
        unknown = [c for c in cats if c not in types and c not in areas
                   and c not in packages and c not in kinds]
        if unknown:
            errors.append(f"{rel}: unknown categories {unknown}")
        if found and types[found[0]] == "development":
            if not str(fm.get("source-url", "")).startswith("https://"):
                errors.append(f"{rel}: development posts need source-url")
            if not fm.get("related"):
                errors.append(f"{rel}: development posts need related CTTIR resources")
    # Everything that is rendered or feeds the rendering.
    sources = [*ROOT.glob("*.qmd"), *ROOT.glob("posts/*/index.qmd"), *ROOT.glob("topics/*.qmd"),
               *ROOT.glob("_data/*.yml"), *ROOT.glob("_partials/*.qmd")]
    for src in sources:
        terms = blocked_terms(src.read_text(encoding="utf-8"))
        if terms:
            errors.append(f"{src.relative_to(ROOT)}: security or military content is not published here {terms}")
    gen = subprocess.run([sys.executable, str(ROOT / "scripts/build_topics.py"), "--check"])
    if gen.returncode:
        errors.append("generated pages are out of date")
    if errors:
        print("Post check failed:", *errors, sep="\n  ", file=sys.stderr)
        return 1
    print(f"posts OK: {len(posts)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
