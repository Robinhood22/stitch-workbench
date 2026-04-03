# Design Validation Protocol

Use this protocol when validating whether the plugin is producing genuinely top-tier design direction rather than polished sameness.

This protocol exists because good-looking screens are not enough. Current award programs repeatedly evaluate overall experience, interaction quality, trust, responsibility, and distinctiveness together.

## External Calibration Sources

Calibrate against these external bars:

- Awwwards
  - design, usability, creativity, and content
- Webby Awards
  - content, structure and navigation, visual design, functionality, interactivity, innovation, and overall experience
- UX Design Awards
  - relevance, empowerment, innovation, responsibility, holistic thinking, and design and experience quality
- Apple Design Awards
  - interaction, inclusivity, innovation, visuals and graphics, delight, and social impact
- usability testing research
  - validate with observed task success whenever the product is high-stakes or repeated-use

## Reference Classes

Do not pick three arbitrary references.

Every serious design validation should include:

- one category incumbent
  - the product users already understand
- one current award-level outlier
  - the reference that proves the category can feel more distinctive
- one trust, utility, or inclusion leader
  - the reference that handles clarity, accessibility, or responsibility exceptionally well

When the product is AI or data-heavy, the third reference should usually be a transparency or trust leader.

## Four Bars To Clear

A direction is not top-tier unless it clears all four bars:

1. Jury bar
   - would this hold up on visual craft, usability, overall experience, and originality?
2. Category bar
   - is this stronger than category median, not merely different from its sibling variants?
3. Safety bar
   - does trust, responsibility, clarity, and state behavior hold under stress?
4. Implementation bar
   - can this survive responsive layouts, reduced-motion, and production constraints without collapsing into generic UI?

## Validation Workflow

1. Choose the scenario.
   - flagship marketing
   - trust-heavy dashboard
   - onboarding or sensitive flow
   - dense workflow
   - settings or support
2. Gather the three reference classes.
3. Write a one-sentence quality hypothesis.
   - why this direction should win against both the category incumbent and the current outlier
4. Run the first-glance test.
   - what should a user understand within 3 seconds?
5. Run the proof test.
   - what evidence, product truth, or operational signal appears before persuasion copy?
6. Run the resilience test.
   - mobile collapse
   - reduced-motion behavior
   - loading, empty, error, and disabled states
   - stale or uncertain data when relevant
7. Run the inclusion and responsibility test.
   - accessibility
   - tone and cognitive load
   - localization or age-band fit when relevant
   - privacy, explainability, provenance, or safety cues when relevant
8. Run the category-leadership test.
   - after a short glance and break, what remains in memory?
   - is it product truth or mere styling?
9. Run the benchmark-delta test.
   - what does this beat from the incumbent?
   - what does it beat from the award-level outlier?
   - what does it match from the trust or inclusion leader?
   - what evidence supports those claims?
10. Route failures.
   - missing direction: route to `stitch-prompt`
   - weak system logic: route to `stitch-design-system`
   - weak translation into code: route to `stitch-to-code`
   - fidelity or polish mismatch: route to `stitch-review`

## Scenario Stress Tests

## Flagship Marketing

Require:

- one dominant promise
- one memorable signature move
- one real proof object above the fold
- mobile-first hierarchy that still reads instantly

Reject when:

- the product could be swapped for a competitor with minimal copy changes
- the hero relies on atmosphere without product truth
- the first screen is stylish but directionless

## Trust-Heavy Dashboard

Require:

- provenance, timestamps, precision, or decision context
- clear negative, stale, and locked states
- scan speed and density control

Reject when:

- novelty weakens legibility
- numbers look decorative rather than operational
- the design hides uncertainty or data freshness

## Onboarding Or Sensitive Flow

Require:

- emotional reassurance
- clear next step and reversibility
- explicit consent or privacy cues when needed
- low cognitive load across stressed states

Reject when:

- the design feels more persuasive than safe
- errors are visually pretty but operationally unclear
- users cannot tell how far they are, what is optional, or how to recover

## Dense Workflow

Require:

- hierarchy that survives repeated use
- strong focus states
- keyboard, filter, or table logic when applicable
- restrained signature styling

Reject when:

- visual branding competes with scan speed
- layout density collapses on smaller screens
- motion delays task completion

## Validation Questions

Ask these at the end of every serious run:

- Is the strongest part of the experience the actual product truth?
- Does the direction feel recognizably above category median?
- Would this still feel excellent if decorative effects were removed?
- Would this still work for a tired, distracted, or first-time user?
- Would this still feel premium on mobile and under production constraints?

If any answer is no, the direction is not ready to call category-leading.
