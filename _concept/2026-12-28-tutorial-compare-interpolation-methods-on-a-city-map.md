---
title: "Compare interpolation methods on a city map"
date: 2026-12-28
date-modified: 2026-12-28
tags: [concept]
status: concept
draft: true
kind: tutorial
related-project: CTTIR/tutorials
description: "How to choose the best spatial interpolation for urban air quality data"
source-url: "https://www.geographyrealm.com/explore-spatial-interpolation/"
source: "Geography Realm"
related:
  - title: "Spatial Interpolation of Pressure Data (for Display) · pressR"
    url: "https://cttir.github.io/tutorials/tutorials/research-tools/pressr-pr-interpolate.html"
---

# Compare interpolation methods on a city map

This tutorial outline awaits revision and approval.

## Learning question

How to choose the best spatial interpolation for urban air quality data

## What the new work adds

Extends pressR interpolation by adding spline and kriging methods for comparison on a city map

## Proposed sequence

1. load simulated air quality points for a city grid
2. apply IDW spline and kriging to create three surfaces
3. overlay results on a single interactive map

## Worked example to develop

Create an interactive map showing three interpolation methods for simulated NO2 levels across a city

## Validation before publication

Compare contour smoothness and point deviation to assess method suitability

## Reading

- [New development](https://www.geographyrealm.com/explore-spatial-interpolation/) (2026-12-27)
- [Related tutorial](https://github.com/CTTIR/tutorials/blob/74a822163852d86d21acbcf7b92c5b2a17e9e96b/tutorials/research-tools/pressr-pr-interpolate.qmd)
