---
name: stitch-to-code
description: Turn synced Stitch output into implementation work by extracting tokens, mapping structure into the local stack, and routing to the best code-focused skill. Use when Codex has local Stitch HTML or screenshots and needs to build or update product UI from them.
---

# Stitch To Code

## Overview

Use this skill after `stitch-sync`, not before. Treat Stitch HTML and screenshots as high-signal reference material, then route to the best implementation path for the actual repo.

## Expected Inputs

- `DESIGN.md`
- `.stitch/cache/screens/<projectId>/<screenId>/screen.html`
- preferably `.stitch/cache/screens/<projectId>/<screenId>/screen.png`

## Workflow

1. Read the local design system.
   - `DESIGN.md`
2. Read the synced Stitch assets.
   - HTML for structure and tokens
   - screenshot for visual hierarchy and fidelity
3. Extract reusable tokens.
   - Run `python3 ../../scripts/extract_design_tokens.py --input <screen.html>`
4. Choose the implementation path.
   - shadcn project: route to the Build Web Apps `shadcn` skill
   - React or Next.js project: route to the Build Web Apps `frontend-skill` and `react-best-practices`
   - existing in-house design system: adapt to repo conventions instead of importing raw Stitch structure
5. Translate, do not transplant.
   - componentize sections
   - map tokens into the repo theme
   - preserve semantics and interaction intent
   - keep `.stitch/cache` as reference, not production code
6. Finish by routing to `../stitch-review/SKILL.md`.

## Rules

- Do not paste a full Stitch `<html>` document into the app.
- Do not overwrite app-level tokens blindly.
- Prefer the smallest diffs that achieve clear fidelity.
- If local product constraints intentionally differ from Stitch, record the divergence instead of chasing exact parity.

## When No App Exists

If the user has no frontend code yet, a lightweight prototype is acceptable. Even then:

- separate tokens from page structure
- keep the synced source artifacts intact
- avoid locking the repo into raw Stitch output as the long-term architecture
