---
name: stitch-design-system
description: Create, refine, and sync a project design system between local DESIGN.md and Stitch design-system tools. Use when Codex needs to define or update product aesthetics, typography, color, spacing, motion, shape, or apply a design system across Stitch screens.
---

# Stitch Design System

## Overview

Use this skill when the hard part is not one screen, but the system behind many screens. Keep `DESIGN.md` as the local source of truth and use Stitch tools to mirror or apply that system.

Before proposing anything, read:

- `DESIGN.md` when it exists
- `../../references/award-ui-playbook.md`

The design system should not be "coherent" in the abstract. It should have a named thesis, a category baseline, explicit risks, a short banlist, and 1-2 signature moves that make the product memorable without hurting clarity.

It should also define:

- the first impression the product must create
- the trust signals the user should feel immediately
- the tone of voice for labels and supporting copy
- the state behavior that keeps the system usable under stress

## Workflow

1. Ground locally first.
   - Read `DESIGN.md` if it exists.
   - If it does not exist, infer a coherent system from product context, existing UI, user goals, and the award playbook before touching Stitch.
2. Run a landscape scan before choosing a direction.
   - identify 3 benchmark products or adjacent references
   - classify them as incumbent, award-level outlier, and trust or inclusion leader
   - write what the category baseline gets right
   - write what should be intentionally broken or surpassed
   - write why this system should not look like category median
3. Run a direction selection gate before choosing tokens.
   - Write 2 contrasting system directions.
   - Give each direction a one-sentence product promise.
   - Name the risk profile for each direction.
   - Limit each direction to 1-2 signature moves.
   - Name likely failure modes for each direction.
   - Reject the losing direction explicitly, including why adjacent archetypes were not chosen.
4. Choose a direction before choosing tokens.
   - Pick one primary archetype from the playbook only after the gate passes.
   - Apply a scenario overlay when the domain demands it.
   - Name the category baseline you are keeping.
   - Name what must stay familiar.
   - Name what one thing is allowed to feel new.
   - Name how that novelty scales across flagship, workflow, and stressed states.
   - Name the deliberate risks you are taking.
   - Limit the system to 1-2 signature moves.
5. Propose a real design system.
   - Cover aesthetic direction, typography, color, spacing, layout, motion, shape, and component grammar.
   - Cover first impression, tone of voice, state behavior, trust signals, content hierarchy, proof model, and density model.
   - Cover inclusion, cognitive load, performance resilience, and responsibility cues when relevant.
   - State what the product should feel like.
   - State what it must not feel like.
   - Name the safe choices and the risks separately.
   - Write a banlist for overused patterns you are explicitly rejecting.
6. Define system invariants and surface classes.
   - Cover flagship or marketing surfaces.
   - Cover onboarding or guided flow surfaces.
   - Cover transaction or form surfaces.
   - Cover dense workflow surfaces.
   - Cover settings or support surfaces.
   - Define where signature moves are allowed, softened, or banned.
   - Define semantic token roles, state coverage, and breakpoint collapse rules.
7. Stress-test the direction against the quality bar.
   - first impression and credibility
   - clarity of primary task
   - navigation and hierarchy
   - visual craft and restraint
   - distinctiveness
   - content credibility
   - domain fit and decision safety
   - trust, accessibility, and responsibility
   - benchmark-delta versus incumbent, outlier, and trust leader
   - If the system fails any of those, fix the system before touching Stitch.
8. Inspect existing Stitch systems.
   - Call `list_design_systems(projectId)` before creating anything new.
9. Update or create the Stitch system.
   - If a matching system exists, use `update_design_system`.
   - If none exists and the user wants a new one, call `create_design_system`.
   - Immediately follow a create with `update_design_system`, as required by the Stitch tool contract.
10. Apply only when the user intends screen updates.
   - Use `get_project` to discover available screen instances.
   - Call `apply_design_system` only for the selected screen instances.
11. Mirror accepted decisions back into `DESIGN.md`.

## DESIGN.md Contract

Keep these sections explicit:

- product context
- audience and primary tasks
- benchmark references
- benchmark reference roles
- first impression and trust goals
- rejected directions and rejection reasons
- chosen archetype
- scenario overlay
- design thesis
- why this should not look like category median
- familiarity versus differentiation budget
- safe choices
- deliberate risks
- signature moves
- banlist
- aesthetic direction
- typography
- color
- surfaces and shape
- spacing
- layout
- content hierarchy
- proof modules
- density model
- surface classes
- signature move usage rules
- component grammar
- motion
- content and tone of voice
- domain risk profile
- state severity matrix
- key state behavior
- breakpoint behavior
- imagery and illustration approach
- content evidence rules
- accessibility and trust rules
- inclusion and localization rules
- performance and resilience budget
- AI or data transparency rules
- CTA priority model
- non-negotiable trust rules
- decisions log

If Stitch and local decisions drift, fix the drift in `DESIGN.md` instead of leaving the system ambiguous.

## System Invariants and Surface Classes

Define the system across these classes before calling it ready:

- flagship or marketing
  - highest signature-move budget
  - strongest first-impression responsibility
- onboarding or guided flow
  - softened signature moves
  - certainty, pacing, and reassurance matter more than spectacle
- transaction or form
  - trust and completion clarity override novelty
- dense workflow
  - scan speed, density control, and keyboard or table logic override decorative styling
- settings or support
  - system consistency matters, but signature moves should be minimal

For every class, define:

- dominant hierarchy model
- CTA priority model
- semantic token roles
- required states
- mobile and tablet collapse behavior
- reduced-motion and constrained-environment behavior
- where signature moves are allowed, reduced, or banned

## Stitch Mapping

Map local decisions into the Stitch design-system payload with these priorities:

- overall design thesis and archetype
- safe baseline versus deliberate risks
- color palette and semantic colors
- typography families and intended roles
- shape and corner language
- light and dark appearance
- free-form design notes that preserve mood, hierarchy, signature moves, and interaction intent

## System Quality Gates

Before treating the system as ready, confirm:

- the above-the-fold promise is obvious and credible
- the system defines one dominant hierarchy model
- the system defines one CTA priority model
- the system names one or two signature moves and where they are allowed
- the familiarity versus differentiation budget is explicit
- the proof model is stronger than category baseline
- the proof model includes a real proof artifact or sourceable credibility signal
- accessibility rules are explicit enough to survive ambitious visual directions
- inclusion, localization, or cognitive-load rules are explicit when the audience requires them
- performance and resilience expectations are explicit for mobile, reduced motion, and constrained conditions
- motion supports orientation and state change
- tone of voice matches the product and audience
- the system handles high-severity states explicitly
- core actions define default, hover, focus, disabled, loading, error, empty, and success behavior where applicable
- non-negotiable trust rules are explicit for high-risk surfaces
- AI or data-heavy surfaces define privacy, provenance, or explainability cues when relevant
- the system would not be confused with category median
- the system can explain why it beats the benchmark references, not just how it differs
- multiple screens can share the same system without feeling repetitive

## Guardrails

- Do not create a new design system when an update is sufficient.
- Do not mix multiple archetypes into one vague hybrid.
- Do not apply more than 2 signature moves to a product system.
- Do not take risks in readability, affordance, or trust for the sake of novelty.
- Do not apply a design system to every screen by default when the project has multiple distinct flows.
- Do not let screen-level edits quietly override system-level decisions.
- Keep implementation work out of this skill. Route code work to `../stitch-to-code/SKILL.md`.

## Decision Rules

- If the product is high-trust or workflow-heavy, take creative risks in typography, composition, or surface treatment before taking risks in controls or dense task areas.
- If the product is high-stakes, define proof model and state severity before styling.
- If the system cannot explain what stays familiar versus what feels new, it is not ready.
- If the layout is unconventional, keep typography and motion disciplined.
- If color is bold, reduce decorative noise elsewhere.
- If the first impression is dramatic, make downstream workflow regions calmer.
- If the user asks for "award-winning," interpret that as "distinctive and defensible," not "maximal."
