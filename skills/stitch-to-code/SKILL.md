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
   - preserve the chosen archetype, deliberate risks, and signature moves
2. Read the synced Stitch assets.
   - HTML for structure and tokens
   - screenshot for visual hierarchy and fidelity
3. Write down the preservation contract.
   - the primary task the screen must make obvious
   - the non-negotiables that must survive implementation
   - the allowed adaptations
   - the flexible zones
   - the forbidden regressions
4. Write down the winning-direction handoff.
   - the primary task the screen must make obvious
   - the one signature outcome to preserve
   - the dominant layout principle
   - the typography hierarchy model
   - the interaction tone
   - the proof model to preserve
   - the density model to preserve
   - the state severity areas that cannot be flattened
   - the exact elements that must remain restrained
5. Build a component inventory before code changes.
   - classify primitives
   - classify composites
   - classify one-off moments
   - promote repeated patterns into reusable components or tokens before page polish
6. Extract reusable tokens.
   - Run `python3 ../../scripts/extract_design_tokens.py --input <screen.html>`
7. Choose the implementation path.
   - shadcn project: route to the Build Web Apps `shadcn` skill
   - React or Next.js project: route to the Build Web Apps `frontend-skill` and `react-best-practices`
   - existing in-house design system: adapt to repo conventions instead of importing raw Stitch structure
8. Translate, do not transplant.
   - componentize sections
   - map tokens into the repo theme
   - preserve semantics and interaction intent
   - preserve the few signature moves that give the design its identity
   - keep `.stitch/cache` as reference, not production code
9. Run a preservation audit before scoring.
   - compare desktop and mobile breakpoints when applicable
   - verify core states, not only the happy path
10. Score the implementation before calling it ready.
11. Finish by routing to `../stitch-review/SKILL.md`.

## Winning-Direction Handoff

Do not start coding until the winning direction is explicit.

Write down:

- the primary task the screen must make obvious
- the one signature visual move to preserve
- the dominant layout behavior
- the typography hierarchy model
- the interaction tone
- the proof model
- the density model
- the state severity areas
- the parts of the screen that must stay restrained
- the non-negotiables that must not be diluted
- the flexible zones that may adapt to the repo

If that summary is weak, route back to `../stitch-prompt/SKILL.md`.

## Preservation Contract

Before implementation, write down:

- non-negotiables
- allowed adaptations
- flexible zones
- forbidden regressions

If implementation diverges from the Stitch reference or `DESIGN.md`, record:

- the source constraint
- the affected element
- the visual consequence
- the compensating move used to preserve the direction

## Preservation Checklist Artifact

Write a concrete checklist before review that maps:

- non-negotiable
- source reference
- affected component or region
- affected token or state
- affected breakpoint

This should make preservation traceable rather than purely verbal.

## Translation Rules

- preserve information order and hierarchy outcome
- preserve CTA emphasis and action confidence
- preserve semantic token intent
- preserve breakpoint hierarchy
- preserve state behavior
- preserve one proof object exactly
- simplify any secondary flourish that does not survive implementation cleanly
- never import three separate novelty cues from the reference into production code
- ban ad hoc colors, spacing, radius, and motion values that are not traceable to repo tokens or `DESIGN.md`
- treat `.stitch/cache` as the source of inspiration, not the final architecture

## Preservation Audit

Before scoring:

- compare the built UI against the synced reference at the same breakpoint
- compare desktop and mobile when both matter
- verify core states, not only the default view
- fail if any named non-negotiable is missing, diluted, or replaced by a generic equivalent
- fail if the proof model, hierarchy model, or CTA priority changed unintentionally
- fail if the implementation preserved surface style but lost decision clarity or state rigor

## Implementation Scoring Pass

Before calling the work ready, score the built UI against the same review rubric used in `../stitch-review/SKILL.md`.

Minimum ship bar:

- task clarity >= `8`
- system coherence >= `8`
- interaction trust and usability >= `8`
- brand distinctiveness >= `7`
- total weighted score >= `80`

## Rules

- Do not paste a full Stitch `<html>` document into the app.
- Do not overwrite app-level tokens blindly.
- Prefer the smallest diffs that achieve clear fidelity.
- If local product constraints intentionally differ from Stitch, record the divergence instead of chasing exact parity.
- Do not sand off every strong visual idea during implementation.
- Do not let raw Stitch section structure quietly become the real design system.

## When No App Exists

If the user has no frontend code yet, a lightweight prototype is acceptable. Even then:

- separate tokens from page structure
- keep the synced source artifacts intact
- avoid locking the repo into raw Stitch output as the long-term architecture
