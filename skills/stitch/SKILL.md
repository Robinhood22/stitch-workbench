---
name: stitch
description: Coordinate Stitch MCP work for project discovery, readiness checks, project and screen resolution, and routing to deeper Stitch workflows. Use when Codex needs to browse Stitch projects, inspect screens, sync Stitch assets locally, turn Stitch output into code, review local UI against Stitch designs, or work from a DESIGN.md-driven Stitch flow.
---

# Stitch

## Overview

Use this skill as the umbrella entrypoint for Stitch work. Start with a read-only readiness probe, resolve titles to IDs, then route to the narrowest Stitch workflow.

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

- `DESIGN.md`, brand system, theme tokens, or global visual direction:
  `../stitch-design-system/SKILL.md`
- Weak, vague, or under-specified generation/edit prompts:
  `../stitch-prompt/SKILL.md`
- Local syncing of HTML, screenshots, or metadata:
  `../stitch-sync/SKILL.md`
- Turning synced Stitch output into repo code:
  `../stitch-to-code/SKILL.md`
- Comparing local UI against Stitch output:
  `../stitch-review/SKILL.md`

## Model and Device Defaults

- Default `modelId` to `GEMINI_3_1_PRO` when design quality matters.
- Use `GEMINI_3_FLASH` for fast exploratory loops.
- Default `deviceType` to the target product surface or the existing Stitch screen. If unclear, use `AGNOSTIC`.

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
