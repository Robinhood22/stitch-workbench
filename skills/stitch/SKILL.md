---
name: stitch
description: Coordinate Stitch MCP work for project discovery, readiness checks, project and screen resolution, and routing to deeper Stitch workflows. Use when Codex needs to browse Stitch projects, inspect screens, sync Stitch assets locally, turn Stitch output into code, review local UI against Stitch designs, or work from a DESIGN.md-driven Stitch flow.
---

# Stitch

## Overview

Use this skill as the umbrella entrypoint for Stitch work. Its job is to take a rough idea, find a strong design direction, test a few serious options, pick a winner, and only then move into generation, sync, review, or code.

If the user wants better design quality and there is no named design thesis yet, do not jump straight to generation. Route to the system and prompt stages first.

This skill should feel like the front door to a premium design workflow, not a menu of Stitch operations.

## Golden Path

Default flow:

1. Run a silent readiness check.
2. Define the market context, category baseline, and 2-3 materially different concept theses.
3. Pick the strongest thesis.
4. Generate anchored variants inside that winning thesis.
5. Rank the variants with `../stitch-review/SKILL.md`.
6. Sync the winning direction into `DESIGN.md` with `../stitch-design-system/SKILL.md`.
7. Validate the winner against `../../references/design-validation-protocol.md`.
8. Only then generate, edit, sync, review, or hand off to code.

The user should feel like they are being guided by a design director, not handed a bag of tools.

## First-Run Decision Tree

Use this deterministic sequence unless the user gives a more specific request:

1. Run a silent readiness check.
2. If Stitch auth is not ready, stop and explain how to fix the global MCP configuration.
3. If the user names an existing project or screen, resolve it by title before asking for anything else.
4. If the user wants "better," "premium," "award-winning," or "stronger" design and there is no winning thesis yet:
   - run category scan
   - refuse screen generation if proof object, dangerous state, or familiarity-versus-differentiation budget are unresolved
   - define 2-3 materially different concept theses
   - document what must stay familiar and what one thing may feel new
   - pick the strongest thesis before generation
5. If the user already has a winning thesis but no system contract, route to `../stitch-design-system/SKILL.md`.
6. If the user has a winning screen and wants local implementation, route to `../stitch-sync/SKILL.md` and then `../stitch-to-code/SKILL.md`.
7. If the user has implementation and wants quality validation, route to `../stitch-review/SKILL.md`.

## User Intents

Natural-language intents to route from:

- "design this product"
- "give me 3 directions"
- "pick the strongest one"
- "define the design system"
- "generate the first screen"
- "turn this into code"
- "review fidelity"
- "benchmark this design"
- "validate whether this is actually top-tier"

## Readiness First

1. Probe Stitch with a read-only call such as `list_projects`.
2. If the call fails with authentication or authorization errors, stop and say Stitch is configured but not ready.
3. Point the user to the global Codex MCP configuration instead of inventing repo-local auth.

Current expected global shape:

- `~/.codex/config.toml`
- `[mcp_servers.stitch]`
- `url = "https://stitch.googleapis.com/mcp"`
- header-based auth such as `X-Goog-Api-Key`

## Resolve Context Before Acting

- Prefer project and screen titles over raw IDs.
- Resolve project titles through `list_projects`.
- Resolve screen titles through `list_screens`.
- When calling `get_screen`, provide all three fields currently required by the MCP surface:
  - `name`
  - `projectId`
  - `screenId`
- Keep local title-to-ID state in `.stitch/metadata.json` through `../stitch-sync/SKILL.md`.

## Route Quickly

- No auth or readiness:
  stop, explain the global MCP fix, and do not continue
- Rough idea, beauty request, no winning thesis:
  `../stitch-prompt/SKILL.md` then `../stitch-design-system/SKILL.md`
- `DESIGN.md`, brand system, theme tokens, or global visual direction:
  `../stitch-design-system/SKILL.md`
- Weak, vague, or under-specified generation or edit asks:
  `../stitch-prompt/SKILL.md`
- Existing project or screen that needs local references:
  `../stitch-sync/SKILL.md`
- Synced Stitch output that needs repo code:
  `../stitch-to-code/SKILL.md`
- Local UI that needs scoring or fidelity review:
  `../stitch-review/SKILL.md`

## Model and Device Defaults

- Default `modelId` to `GEMINI_3_1_PRO` when design quality matters.
- Use `GEMINI_3_FLASH` for fast exploratory loops.
- Default `deviceType` to the target product surface or the existing Stitch screen. If unclear, use `AGNOSTIC`.

When the request is "make it look great" or "make it award-winning":

- run a silent readiness check
- define the category baseline, risk profile, and proof expectations
- choose benchmark references by role: incumbent, outlier, trust leader
- refuse generation until proof object, dangerous state, and familiarity budget are explicit
- create 2-3 materially different concept theses before any screen generation
- write what must stay familiar and what one thing may feel new
- pick the strongest thesis second
- generate 3 anchored variants inside that thesis third
- rank the variants with `../stitch-review/SKILL.md`
- validate the winner against `../../references/design-validation-protocol.md`
- sync the winning direction into `DESIGN.md` before implementation

## Mutation Guardrails

Never auto-retry these operations after timeouts or connection errors:

- `create_project`
- `create_design_system`
- `update_design_system`
- `apply_design_system`
- `generate_screen_from_text`
- `edit_screens`
- `generate_variants`

Those calls are not safely idempotent. If the response is ambiguous, inspect Stitch state later with read-only tools before deciding what happened.

## Rules

- Do not ask the user for IDs if the titles are discoverable.
- Do not silently create duplicate projects or screens.
- Do not treat raw Stitch HTML as final production code.
- Do not store secrets, tokens, or auth headers in repo files or `.stitch/`.
- Do not call Stitch with a vague beauty request when the real problem is missing direction.
- Do not skip direction selection when the user asks for premium quality but the current system is still generic.
- Do not turn a first-run experience into a scavenger hunt across skill files.
- Do not call a direction top-tier until it clears the external validation protocol.
- Do not proceed to generation while proof object, dangerous state, or familiarity budget remain unresolved.
