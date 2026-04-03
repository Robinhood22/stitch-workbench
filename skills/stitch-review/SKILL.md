---
name: stitch-review
description: Compare local UI against Stitch screens and drive the smallest high-value fix loop. Use when Codex needs to audit fidelity between implemented UI and Stitch output, find missing regions or token drift, or decide whether a screen is ready to ship.
---

# Stitch Review

## Overview

Use this skill when the code exists and the question is fidelity. Compare the local implementation against synced Stitch output, then fix or report the smallest set of changes that materially improves the result.

## Workflow

1. Confirm the reference exists.
   - synced screenshot
   - synced HTML when available
   - `DESIGN.md`
2. Inspect the local UI with browser tools when possible.
3. Compare against Stitch on the dimensions that matter:
   - missing regions
   - layout hierarchy
   - spacing rhythm
   - typography
   - color and token drift
   - key interactive states
4. Classify the mismatch:
   - design fidelity issue
   - product/content divergence
   - implementation bug
   - intentional local adaptation
5. Apply the smallest high-value fixes or return concise findings.

## What To Optimize For

- strong first-screen resemblance where it matters
- correct information hierarchy
- coherent token usage
- product-appropriate behavior, not empty pixel matching

## Secondary Signals

Use the Build Web Apps `web-design-guidelines` skill as a secondary quality check, not as a substitute for the Stitch source of truth.

## Guardrails

- Do not rewrite the screen from scratch when 2-3 targeted fixes solve the problem.
- Do not treat every difference as a bug when the product intentionally diverged.
- Separate visual fidelity problems from content or scope decisions.
- If the problem is architectural rather than cosmetic, route back to `../stitch-to-code/SKILL.md`.
