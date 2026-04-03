---
name: stitch-review
description: Compare local UI against Stitch screens and drive the smallest high-value fix loop. Use when Codex needs to audit fidelity between implemented UI and Stitch output, find missing regions or token drift, or decide whether a screen is ready to ship.
---

# Stitch Review

## Overview

Use this skill when the code exists and the question is fidelity. Compare the local implementation against synced Stitch output, then fix or report the smallest set of changes that materially improves the result.

Read `../../references/award-ui-playbook.md` before judging variants or final UI. The review bar is not "close enough." It is clarity, trust, craft, and distinctiveness working together.

Also read `../../references/design-validation-protocol.md` when the user asks whether a direction is truly top-tier, category-leading, or ready to benchmark against the market.

## Workflow

1. Confirm the reference exists.
   - synced screenshot
   - synced HTML when available
   - `DESIGN.md`
2. Inspect the local UI with browser tools when possible.
3. Check the system contract before visual taste.
   - chosen archetype
   - signature move
   - hierarchy model
   - tone
   - allowed risk zones
   - CTA priority model
   - proof model
   - state severity expectations
   - non-negotiable trust rules
4. Classify the screen before scoring it.
   - flagship or marketing
   - onboarding or guided flow
   - transaction or form
   - dense workflow
   - settings or support
5. Compare against Stitch on the dimensions that matter:
   - missing regions
   - layout hierarchy
   - spacing rhythm
   - typography
   - color and token drift
   - key interactive states
6. Score the design before changing it:
   - clarity of primary task
   - hierarchy and navigation
   - visual craft and restraint
   - distinctiveness and memorability
   - content credibility and tone
   - trust, accessibility, and responsible interaction
   - experience resilience when relevant
7. Classify the mismatch:
   - design fidelity issue
   - product/content divergence
   - implementation bug
   - intentional local adaptation
8. Apply the smallest high-value fixes or return concise findings.

## Award-Quality Scoring Rubric

Score each candidate or implemented screen from `0` to `10` on these dimensions, then calculate a weighted total out of `100`.

- task clarity and hierarchy - `20`
  - Is the primary action obvious within 3 seconds?
  - Is the information hierarchy unmistakable?
- structure and navigation - `10`
  - Can the user tell where to go next and how the screen is organized?
- proof and content credibility - `10`
  - Does the screen show believable evidence, grounded claims, and clear product truth?
- system coherence - `15`
  - Do typography, spacing, surfaces, and color feel like one system?
- interaction trust and usability - `15`
  - Are controls legible, states obvious, and motion supportive?
- domain fit and decision safety - `10`
  - Does the design fit the product's risk profile, density needs, and consequence of error?
- brand distinctiveness - `10`
  - Is there at least one memorable, product-appropriate visual move?
- visual craft and polish - `5`
  - Are alignment, rhythm, contrast, and composition notably refined?
- restraint and focus - `5`
  - Does the screen avoid decorative noise and novelty overload?

Hard gates:

- reject any direction with task clarity below `7`
- reject any direction with structure and navigation below `7`
- reject any direction with proof and content credibility below `7`
- reject any direction with system coherence below `7`
- reject any direction with interaction trust and usability below `7`
- reject any direction with domain fit and decision safety below `7`
- reject any direction whose distinctiveness depends on weak contrast, weak affordances, or reduced readability
- reject any direction that uses placeholder metrics, vague testimonials, fake product chrome, or unverifiable claims as proof

## External Jury Calibration

Before calling a direction top-tier, pressure-test it against these external bars:

- Awwwards
  - design, usability, creativity, and content must all hold up together
- Webby Awards
  - overall experience, structure and navigation, functionality, and interactivity must still feel strong
- UX Design Awards
  - relevance, empowerment, responsibility, and design quality must all be visible
- Apple Design Awards
  - interaction, inclusivity, innovation, visuals, and delight should be appropriately represented for the product type

Use those criteria to challenge the score, not merely to decorate the language around it.

## DESIGN.md Pre-Score Checklist

Fail before scoring if the screen violates any named non-negotiable in `DESIGN.md`, especially:

- CTA priority model
- proof model
- state severity expectations
- non-negotiable trust rules
- surface-class behavior
- signature move usage rules

## Screen-Class Calibration

Adjust emphasis by screen class before scoring:

- flagship or marketing
  - distinctiveness and recall matter more, but clarity still cannot fall below the hard gate
- onboarding or guided flow
  - reassurance, progress clarity, and state recovery matter more than spectacle
- transaction or form
  - decision safety, focus states, and completion confidence matter more than novelty
- dense workflow
  - scan speed, density handling, and interaction clarity matter more than visible flair
- settings or support
  - calm consistency and obvious controls matter more than brand theater

Do not use one generic notion of "award quality" across all screen classes.

Use these weight presets when a stricter class-specific score is needed:

- flagship or marketing
  - clarity `18`, structure `10`, proof `15`, coherence `12`, interaction `10`, domain `10`, distinctiveness `12`, craft `8`, restraint `5`
- onboarding or guided flow
  - clarity `18`, structure `12`, proof `12`, coherence `10`, interaction `16`, domain `12`, distinctiveness `6`, craft `6`, restraint `8`
- transaction or form
  - clarity `18`, structure `12`, proof `10`, coherence `10`, interaction `18`, domain `14`, distinctiveness `4`, craft `6`, restraint `8`
- dense workflow
  - clarity `18`, structure `15`, proof `10`, coherence `10`, interaction `20`, domain `15`, distinctiveness `3`, craft `4`, restraint `5`
- settings or support
  - clarity `18`, structure `14`, proof `8`, coherence `14`, interaction `18`, domain `12`, distinctiveness `4`, craft `4`, restraint `8`

## Variant Ranking Loop

When multiple Stitch variants or local directions exist:

1. Require each variant to declare its intended axis of difference before scoring.
2. Reject near-duplicate variants before discussing preference.
3. Score all variants against the rubric with concrete evidence, not taste adjectives.
4. Discard any variant that fails a hard gate.
5. Rank the survivors by weighted total.
6. Write a benchmark-delta table against the incumbent, outlier, and trust leader.
7. If the top two variants are within `3` points:
   - keep the stronger hierarchy and interaction model
   - borrow only one distinctive visual move from the runner-up only when both share the same hierarchy model, control language, and tone
   - forbid hybridization when the top variants differ on hierarchy model, control language, or tone
8. Carry forward one winning direction, not a committee blend.

## Boldness vs Gimmick Test

A bold move is valid only if it improves one of:

- hierarchy
- brand recall
- emotional tone
- interaction clarity
- trust

Treat it as a gimmick if it:

- competes with the primary task
- lowers legibility or contrast
- adds motion without teaching or reinforcing state
- introduces a second or third signature visual idea with no clear role
- looks impressive in isolation but weakens day-to-day usability

## Category Leadership and Recall Test

Ask these before treating a direction as top-tier:

- could this plausibly belong to any credible competitor?
- is the most memorable thing the product truth or just the styling?
- after a five-second glance and a five-second break, what remains in memory?

If the answer is "almost any competitor could ship this" or "nothing memorable remains," the direction is not yet category-leading.

## State Rigor Rejection Rules

Fail the screen if any primary flow is missing clear behavior for applicable states:

- default
- hover
- focus
- disabled
- loading
- error
- empty
- success

Also fail when:

- focus visibility is weak or missing
- motion delays or obscures task completion
- error handling looks decorative rather than corrective

## Benchmark-Delta Requirement

Before calling a design category-leading, compare it against:

- the category incumbent
- the award-level outlier
- the trust or inclusion leader

For each reference, write:

- what this screen does better
- what it only matches
- what it still trails
- what concrete evidence supports those claims

If that table is weak, the screen may still be strong, but it is not yet proven category-leading.

## Experience Resilience Rejection Rules

Fail the screen if:

- the mobile hierarchy collapses or loses the main promise
- the signature move only works on a large, ideal viewport
- reduced-motion behavior would remove essential orientation cues without a fallback
- constrained, stale, uncertain, or loading data would make the design feel misleading
- AI or sensitive-data experiences hide provenance, privacy, or explanation cues when users need them

## What To Optimize For

- immediate comprehension of the main task
- one memorable, product-appropriate visual idea
- disciplined system consistency across type, spacing, color, and surfaces
- motion and interaction that clarify rather than decorate
- product-appropriate behavior, not empty pixel matching
- boldness that still survives a usability check
- no more than 1-2 signature moves per screen

## Secondary Signals

Use the Build Web Apps `web-design-guidelines` skill as a secondary quality check, not as a substitute for the Stitch source of truth.

## Decision Rules

- Reject any candidate below 7/10 on clarity, hierarchy, or trust.
- Raise the minimum to `8` on clarity, structure, trust, and domain safety for high-stakes or repeated-use screens.
- If a design is distinctive but confusing, simplify it instead of preserving the gimmick.
- If a design is usable but forgettable, improve one named signature move instead of adding random flair.
- If the screen is repeated-use or high-stakes, let operational excellence beat visible novelty.
- Prefer fixing the highest-leverage mismatch first: focal hierarchy, then layout rhythm, then tokens, then polish.

## Decision Bands

- `80+`
  - high-quality direction, ship or apply only targeted polish
- `70-79`
  - promising, but still missing distinction, trust, or craft in visible areas
- `below 70`
  - reroute through `../stitch-prompt/SKILL.md` or `../stitch-design-system/SKILL.md` before polishing details

For high-stakes or repeated-use screens, treat `85+` as the real ship-ready target.

## Guardrails

- Do not rewrite the screen from scratch when 2-3 targeted fixes solve the problem.
- Do not treat every difference as a bug when the product intentionally diverged.
- Separate visual fidelity problems from content or scope decisions.
- Do not reward spectacle when it weakens task clarity.
- Do not pass a polished screen that violates `DESIGN.md` non-negotiables.
- Do not pass a polished screen that fails external jury calibration.
- If the problem is architectural rather than cosmetic, route back to `../stitch-to-code/SKILL.md`.
