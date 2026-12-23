---
title: "Predicting outcomes from variable-length item sets with resolveR"
date: 2026-12-21
date-modified: 2026-12-21
tags: [concept]
status: concept
draft: true
kind: tutorial
related-project: CTTIR/tutorials
description: "When does a transformer predict a numeric outcome more accurately than a simple model based on item counts?"
source-url: "https://cran.r-project.org/web/packages/resolveR/index.html"
source: "R-universe CRAN builds"
related:
  - title: "Transformers: Overview"
    url: "https://cttir.github.io/tutorials/tutorials/machine-learning/transformer-overview.html"
---

# Predicting outcomes from variable-length item sets with resolveR

This tutorial outline awaits revision and approval.

## Learning question

When does a transformer predict a numeric outcome more accurately than a simple model based on item counts?

## What the new work adds

The existing transformer tutorial introduces attention. The resolveR package lets us compare encoders on sets of items whose order has no meaning.

## Proposed sequence

1. Simulate shopping baskets of different sizes. Make the outcome depend on a particular pair of items and add random noise.
2. Split baskets before training. Fit a count-based linear model, a model with the pair interaction and a transformer on the same training baskets.
3. Compare held-out prediction errors and repeat the evaluation after shuffling item order within each basket.

## Worked example to develop

Use R to simulate one dataset with only additive effects and another with a pair interaction. Plot the paired differences in test error across repeated splits.

## Validation before publication

Report root mean squared error and its variability. Check that the input order does not change predictions materially. Explain when the simpler interaction model suffices.

## Reading

- [New development](https://cran.r-project.org/web/packages/resolveR/index.html) (2026-12-20)
- [Related tutorial](https://github.com/CTTIR/tutorials/blob/74a822163852d86d21acbcf7b92c5b2a17e9e96b/tutorials/machine-learning/transformer-overview.qmd)
