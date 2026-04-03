---
name: stitch-prompt
description: Compile high-signal Stitch generation, edit, and variant prompts from product context, DESIGN.md, existing screens, and user intent. Use when a Stitch request is vague, overloaded, inconsistent, or needs structured prompt guidance before calling mutating Stitch tools.
---

# Stitch Prompt

## Overview

Use this skill to turn fuzzy requests into strong Stitch prompts. The goal is not more words; it is a sharper design thesis, clearer constraints, and a prompt that gives Stitch a real point of view instead of polite sameness.

Before compiling prompts, read:

- `DESIGN.md` when it exists
- `../../references/award-ui-playbook.md`

## Prompt Compiler

Build prompts from these sections when they matter:

- screen goal
- target user and main task
- primary CTA and first impression
- benchmark products and category baseline
- benchmark reference roles
- chosen archetype and design thesis
- scenario overlay from the playbook when relevant
- category baseline to preserve
- deliberate risks
- signature moves
- what the screen must feel like
- what the screen must not feel like
- composition rules and focal regions
- required content and components
- device and state
- design-system guardrails from `DESIGN.md`
- core promise and message ladder
- proof stack and trust evidence
- objection handling and why-act-now logic
- density and repeated-use expectations
- trust and accessibility constraints
- banlist and "do not add" rules
- hard constraints and explicit "do not add" rules

## Preflight

Before generating anything, answer these questions in the prompt:

- What is the primary task?
- What is the primary CTA or next action?
- What must the user understand within 3 seconds?
- Which three reference products define the category baseline?
- Which reference is the category incumbent?
- Which reference is the award-level outlier?
- Which reference is the trust, utility, or inclusion leader?
- What should this keep from the category?
- What should this break from the category?
- Why should this not look like category median?
- What is the design thesis in one sentence?
- Which archetype is driving this screen?
- Which scenario overlay applies?
- What must stay familiar for instant recognition?
- What one thing is allowed to feel new?
- How does that novelty scale down on dense, high-risk, or repeated-use surfaces?
- What category conventions must remain intact?
- Where is the controlled risk?
- What are the 1-2 signature moves?
- What proof object belongs above the fold?
- What is the main objection the design must overcome?
- What state is most dangerous if handled badly?
- How often is this screen used?
- What data or claims must be fresh, explainable, or sourceable?
- What audience maturity or age band applies?
- What inclusion, localization, or cognitive-load constraint matters most?
- What performance, bandwidth, or mobile-resilience constraint matters most?
- If AI or sensitive data is involved, what transparency or privacy cue must be visible?
- What must feel trustworthy?
- Which generic patterns are banned?

If you cannot answer those, route back to `../stitch-design-system/SKILL.md` before calling Stitch.

For high-stakes, claim-heavy, or AI-driven categories, benchmark and proof notes should be source-backed rather than invented from memory alone.

## Generation Prompts

For `generate_screen_from_text`, default to a structure like this:

```text
Design a [screen type] for [product].

Primary task and user:
- [what the user must accomplish]
- [who this is for]
- primary CTA or next action: [what action must feel obvious]

First impression and trust:
- in 3 seconds the user should understand: [product promise]
- it should feel: [credible / warm / premium / expert / calm]
- trust cues: [disclosure, clarity, evidence, reassurance, precision]

Category and market:
- benchmark products: [3 references]
- benchmark roles: [incumbent / outlier / trust leader]
- keep from the category: [safe baseline]
- break from the category: [what should feel fresher]
- scenario overlay: [domain-specific overlay]
- why this will not look category-median: [one sentence]

Design thesis:
- archetype: [chosen archetype]
- category baseline: [what should still feel familiar]
- familiarity budget: [what must stay familiar]
- differentiation budget: [what one thing may feel new]
- novelty scaling: [where the bold move is strong, softened, or banned]
- deliberate risks: [what will make this memorable]
- signature moves: [max 2 visual moves]
- it must feel: [3-5 adjectives]
- it must not feel: [3-5 adjectives]

Composition:
- focal region: [where the eye should land first]
- layout behavior: [grid-disciplined / editorial / modular]
- density: [calm / balanced / dense]
- hierarchy rules: [how emphasis should be created]

System rules:
- typography: [roles and tone]
- color: [palette behavior, not only hex values]
- surfaces and shape: [surface contrast, corner language]
- motion budget: [minimal / intentional / expressive]

Required content:
- [components, data, sections]

Content strategy:
- core promise: [what the product is promising]
- message ladder: [claim -> proof -> payoff]
- proof stack: [what evidence must appear and in what order]
- main objection: [what the design must answer]
- why act now: [urgency or decision cue]
- section sequence: [hero -> proof -> detail -> close]

Trust and content:
- tone of voice: [clear, concise, premium, humane, etc.]
- accessibility: [contrast, readable type, obvious controls]
- inclusion and cognitive load: [language, age-band fit, localization, reassurance]
- credibility: [realistic content, precise labels, no filler]
- proof and reality: [real screenshots, product truth, provenance, disclosures]
- states: [loading, empty, error, success, hover, focus]
- density and repeated-use behavior: [calm / balanced / dense, plus frequency of use]
- resilience: [mobile collapse, reduced motion, low bandwidth, uncertain data]
- responsibility: [privacy, explainability, provenance, safety cue]

Avoid:
- [anti-patterns, generic filler, unwanted sections]
```

Do not leave the archetype implied. Name it.
Do not leave the risk implied. Name it.
Do not leave the banlist implied. Name it.

## Prompt Quality Gates

Before sending a prompt to Stitch, confirm:

- there is exactly one primary task
- there is one primary CTA for marketing screens or one primary next action for workflow screens
- the prompt names one signature visual move, not three
- the prompt includes a benchmark view of the category
- the prompt uses benchmark references by role, not by mood alone
- the prompt explicitly says what stays familiar and what gets differentiated
- the prompt includes key states, not just the default screen
- the prompt includes a proof object and objection-handling logic
- the prompt includes trust and accessibility cues
- the prompt includes resilience and responsibility cues when relevant
- the prompt does not rely on placeholder metrics, vague testimonials, or decorative credibility
- the prompt includes at least one explicit anti-pattern to avoid
- the prompt does not rely on vague adjectives alone
- the prompt does not confuse novelty with quality

## Edit Prompts

For `edit_screens`, make the unchanged areas explicit:

- say what must stay fixed
- say what changes
- say what should become stronger, tighter, calmer, or more prominent
- mention the archetype, risks, and signature moves that must be preserved
- say which generic patterns to remove

If the user says "make it better," rewrite that into concrete design changes before calling Stitch.

## Concept Divergence

Before refinement, generate 2-3 materially different concept theses for the same product problem when the design direction is still open.

For this phase:

- keep the same product, audience, and proof stack
- keep the same benchmark reference roles
- vary the thesis, composition model, and archetype choice
- make each concept state its familiarity budget and one controlled risk
- let the concepts differ meaningfully in how they earn attention and trust
- rank the concepts before generating refinement variants

Use this phase to answer:

- which concept has the strongest market distinction
- which concept has the clearest proof story
- which concept has the strongest first impression without becoming gimmicky

## Variant Prompts

For `generate_variants` after a winning concept thesis exists:

- default `variantCount` to `3`
- default `creativeRange` to `EXPLORE`
- keep the same archetype and primary task across all variants
- require each variant to declare its intended axis of difference
- vary only one major dimension per batch:
  - `LAYOUT`
  - `COLOR_SCHEME`
  - `TEXT_FONT`
  - `IMAGES`
  - `TEXT_CONTENT`
  - `INFORMATION_ARCHITECTURE`
  - `DENSITY`
  - `PROOF_STRATEGY`
  - `STEP_MODEL`
- anchor what must stay fixed:
  - design thesis
  - signature moves
  - proof stack
  - benchmark reference roles
  - trust and accessibility requirements
  - banned patterns

Do not ask for "different versions" without saying what should change and what should remain anchored.

After variants are generated, rank them with this rubric:

- clarity of primary task
- hierarchy and navigation
- visual craft
- distinctiveness
- content credibility
- trust and accessibility
- domain fit and decision safety

Reject any variant below 7/10 on clarity, hierarchy, or trust even if it looks exciting.

If the top two variants are within 3 points, keep the stronger hierarchy and interaction model, then borrow only one signature move from the runner-up only when both variants share the same hierarchy model, control language, and tone.

## Output Handling

If Stitch returns `output_components` suggestions:

- present the suggestions clearly
- if the user accepts one, rerun the call with the accepted suggestion as the new prompt

## Banlist

Ban these by default unless the user explicitly asks for them:

- purple startup gradients
- 3-column icon-circle feature blocks
- centered-everything hero layouts
- equal-weight card grids with no focal point
- decorative motion on every element
- generic glass panels used as the whole visual idea
- filler illustrations or stock-looking scenes
- decorative empty metrics or fake dashboard chrome
- "proof" sections with no real evidence or product truth
- vague testimonials or social proof with no plausible source or mechanism
- abstract AI imagery standing in for the actual product mechanism

## Guardrails

- Do not ship mushy prompts with conflicting priorities.
- Do not mention implementation details that only matter in code.
- Do not stack multiple unrelated visual directions into one prompt.
- Do not ask Stitch for "award-winning" without translating that into a concrete thesis and measurable bar.
- Do not try to differentiate through all axes at once.
- Do not let the signature move compete with the main task.
- Do not let a variant hide near-duplicate ideas behind vague wording.
- Ask only when a missing decision materially changes the screen.
