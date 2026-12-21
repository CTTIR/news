# #news — CTTIR research news

Latest developments around the CTTIR research software suite, each linked to the
tutorials, books and packages it relates to, plus news from the suite itself.

**Live site:** <https://cttir.github.io/news/>

The site shares the look and feel of [#tutorials](https://cttir.github.io/tutorials/)
and feeds the News page of the [CTTIR website](https://cttir.github.io/website/news/).

## Site structure

- **Latest**: the six newest developments and the newest CTTIR news.
- **Developments**: new methods, papers, preprints, packages and data graphics from
  the research community, with their relation to the suite.
- **Topics**: eight thematic areas (spatial biology, spectral imaging, medical imaging,
  gait & pressure, molecular & clinical data, statistics, evidence & consensus,
  infrastructure). Each topic page lists its posts and packages.
- **CTTIR news**: releases, books, courses and events of the suite.
- **Notes**: longer blog entries.
- **Archive**: every entry in one searchable table; RSS at `archive.xml`.

## Content rules

- Only **public** material is presented. `scripts/check_public.py` asks the GitHub API
  for every repository linked from a post, page or `_data/areas.yml` (including
  `*.github.io` sites) and fails unless all of them are public. CI runs it on every
  push and daily.
- **No security-related or military content.** `scripts/content_rules.py` holds the
  blocked terms; `scripts/check_posts.py` applies them to every rendered source.
- English only. Summaries are written in our own words from the published abstract or
  announcement; preprints are marked as not peer-reviewed.

## Writing a post

Create `posts/<YYYY-MM-DD>-<slug>/index.qmd`:

```yaml
---
title: "…"
description: "Two or three sentences, at most 320 characters. Shown in all lists and on the CTTIR website."
date: "YYYY-MM-DD"           # must match the folder name
author: R. Heller
categories:
  - Development              # exactly one type: Development, CTTIR news or Note
  - Spectral imaging         # at least one topic label from _data/areas.yml
  - hyperloom                # optional package names from _data/areas.yml
source-url: https://doi.org/…   # Development posts only
related:                         # Development posts only: CTTIR resources
  - title: "…"
    url: https://cttir.github.io/tutorials/…
---
```

CTTIR news posts may add `Release`, `Teaching` or `Event` as a further category.

## Screening drafts from the VPS

A weekday screening service on the VPS reads a curated set of research feeds, matches new
items against the published tutorials and books and commits drafts marked `draft: true`
to a folder outside the rendered site. Drafts are never published by themselves. After
review, `python tools/promote.py <draft> --area "<topic>" [--package <name>]` turns a
draft into a Development post for editing.

## Building locally

```bash
python scripts/build_topics.py      # after editing _data/areas.yml
GH_TOKEN=$(gh auth token) python scripts/check_public.py
quarto preview                      # or: quarto render  → docs/
```

`docs/news.json` lists every post (title, URL, date, summary, tags) newest first; the
CTTIR website loads it on its News page.

## License

Text is licensed under [CC BY 4.0](LICENSE); code under the [MIT License](LICENSE-CODE.md).
