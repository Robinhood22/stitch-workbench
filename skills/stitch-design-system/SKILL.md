---
name: stitch-design-system
description: Create, refine, and sync a project design system between local DESIGN.md and Stitch design-system tools. Use when Codex needs to define or update product aesthetics, typography, color, spacing, motion, shape, or apply a design system across Stitch screens.
---

# Stitch Design System

## Overview

Use this skill when the hard part is not one screen, but the system behind many screens. Keep `DESIGN.md` as the local source of truth and use Stitch tools to mirror or apply that system.

## Workflow

1. Ground locally first.
   - Read `DESIGN.md` if it exists.
   - If it does not exist, infer a coherent system from product context, existing UI, and user goals before touching Stitch.
2. Propose a real design system.
   - Cover aesthetic direction, typography, color, spacing, layout, motion, and shape.
   - Prefer coherent systems over isolated style tweaks.
   - Name safe category conventions and deliberate risks.
3. Inspect existing Stitch systems.
   - Call `list_design_systems(projectId)` before creating anything new.
4. Update or create the Stitch system.
   - If a matching system exists, use `update_design_system`.
   - If none exists and the user wants a new one, call `create_design_system`.
   - Immediately follow a create with `update_design_system`, as required by the Stitch tool contract.
5. Apply only when the user intends screen updates.
   - Use `get_project` to discover available screen instances.
   - Call `apply_design_system` only for the selected screen instances.
6. Mirror accepted decisions back into `DESIGN.md`.

## DESIGN.md Contract

Keep these sections explicit:

- product context
- aesthetic direction
- typography
- color
- spacing
- layout
- motion
- decisions log

If Stitch and local decisions drift, fix the drift in `DESIGN.md` instead of leaving the system ambiguous.

## Stitch Mapping

Map local decisions into the Stitch design-system payload with these priorities:

- color palette and semantic colors
- typography families and intended roles
- shape and corner language
- light and dark appearance
- free-form design notes that preserve mood, hierarchy, and interaction intent

## Guardrails

- Do not create a new design system when an update is sufficient.
- Do not apply a design system to every screen by default when the project has multiple distinct flows.
- Do not let screen-level edits quietly override system-level decisions.
- Keep implementation work out of this skill. Route code work to `../stitch-to-code/SKILL.md`.
