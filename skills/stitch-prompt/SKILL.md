---
name: stitch-prompt
description: Compile high-signal Stitch generation, edit, and variant prompts from product context, DESIGN.md, existing screens, and user intent. Use when a Stitch request is vague, overloaded, inconsistent, or needs structured prompt guidance before calling mutating Stitch tools.
---

# Stitch Prompt

## Overview

Use this skill to turn fuzzy requests into strong Stitch prompts. The goal is not more words; it is fewer contradictions and clearer design intent.

## Prompt Compiler

Build prompts from these sections when they matter:

- screen goal
- target user and main task
- required content and components
- device and state
- design-system guardrails from `DESIGN.md`
- safe conventions to keep
- deliberate risks to explore
- hard constraints and explicit "do not add" rules

## Generation Prompts

For `generate_screen_from_text`, default to a structure like this:

```text
Design a [screen type] for [product].

Primary task:
- [what the user must accomplish]

Required content:
- [components, data, sections]

Design system:
- [aesthetic direction]
- [type choices]
- [color constraints]
- [spacing/layout rules]

Interaction notes:
- [motion, hover, states, affordances]

Avoid:
- [anti-patterns, generic filler, unwanted sections]
```

## Edit Prompts

For `edit_screens`, make the unchanged areas explicit:

- say what must stay fixed
- say what changes
- say what should become stronger, tighter, calmer, or more prominent
- mention any tokens or structural choices that must be preserved

If the user says "make it better," rewrite that into concrete design changes before calling Stitch.

## Variant Prompts

For `generate_variants`:

- default `variantCount` to `3`
- default `creativeRange` to `EXPLORE`
- name the exact aspects to vary:
  - `LAYOUT`
  - `COLOR_SCHEME`
  - `IMAGES`
  - `TEXT_FONT`
  - `TEXT_CONTENT`

Do not ask for "different versions" without saying what should change and what should remain anchored.

## Output Handling

If Stitch returns `output_components` suggestions:

- present the suggestions clearly
- if the user accepts one, rerun the call with the accepted suggestion as the new prompt

## Guardrails

- Do not ship mushy prompts with conflicting priorities.
- Do not mention implementation details that only matter in code.
- Do not stack multiple unrelated visual directions into one prompt.
- Ask only when a missing decision materially changes the screen.
