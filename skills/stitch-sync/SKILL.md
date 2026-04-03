---
name: stitch-sync
description: Resolve Stitch project and screen metadata and sync screen HTML, screenshots, and cache state into a repo. Use when Codex needs a local copy of Stitch output, a durable title-to-ID cache, or synced screen assets for code generation, QA, or review.
---

# Stitch Sync

## Overview

Use this skill to make Stitch artifacts local and usable. Sync only what the next step needs, then update `.stitch/metadata.json` so later work can refer to titles instead of rediscovering IDs.

## Local Layout

Use this repo layout:

- `.stitch/metadata.json`
- `.stitch/cache/screens/<projectId>/<screenId>/screen.html`
- `.stitch/cache/screens/<projectId>/<screenId>/screen.png`

## Workflow

1. Resolve titles to IDs.
   - `list_projects`
   - `list_screens`
2. Read the source screen.
   - `get_screen(name, projectId, screenId)`
3. Download the available assets.
   - HTML: `../../scripts/fetch_stitch_asset.sh`
   - screenshot: `../../scripts/fetch_stitch_asset.sh`
4. Normalize and persist metadata.
   - `../../scripts/normalize_stitch_metadata.py`
5. Skip downloads when metadata alone is enough.

## Download Rules

- Use stable filenames: `screen.html` and `screen.png`.
- Create parent directories before download.
- If `htmlCode` or `screenshot` is missing, update metadata and say which asset is unavailable.
- Do not guess presigned URLs or fabricate download paths.

## Metadata Rules

Persist enough information for later resolution:

- project id
- project title
- project resource name
- screen id
- screen title
- screen resource name
- local asset paths when synced
- remote download URLs when present

## Asset Script

Use:

```text
../../scripts/fetch_stitch_asset.sh <download-url> <output-path>
```

Use the metadata normalizer like this:

```text
python3 ../../scripts/normalize_stitch_metadata.py \
  --input <raw-json-file> \
  --state-file .stitch/metadata.json
```

## Guardrails

- Do not download `figmaExport` unless the user explicitly asks for it.
- Do not ask for raw IDs when they can be discovered.
- If duplicate titles exist, surface the ambiguity instead of guessing.
