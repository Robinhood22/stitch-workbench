# Award UI Playbook

This playbook translates current award criteria and jury language into practical guidance for Stitch Workbench.

## External Quality Bar

Use this quality bar when generating, ranking, or reviewing UI:

- Awwwards:
  - design matters, but so do usability, creativity, and content
  - practical weight: design `40`, usability `30`, creativity `20`, content `10`
- Webby Awards:
  - content, structure and navigation, visual design, functionality, interactivity, innovation, and overall experience all matter
- UX Design Awards:
  - design quality, relevance, empowerment, innovation, responsibility, and user-centered thinking all matter

The implication is simple:

- do not trade clarity for spectacle
- do not ship polished sameness
- do not treat visuals as separate from trust, utility, and content quality
- do not call something "award-worthy" unless the whole experience holds up

## Benchmark Reference Classes

Every serious exploration should benchmark against:

- one category incumbent
- one current award-level outlier
- one trust, utility, or inclusion leader

Those reference roles are more important than picking three visually similar websites.

When the product is AI, financial, health, or workflow-heavy, the third reference should usually be a leader in clarity, trust, or responsible interaction rather than pure surface styling.

## Working Principles

- define the user job and the above-the-fold promise before styling
- keep one primary task and one primary CTA per screen unless the product truly needs more
- pick one dominant archetype; at most add one light secondary influence
- keep a maximum of two signature moves per screen
- write down the familiarity versus differentiation budget before exploring detail
- decide what must stay familiar, what one thing may feel new, and how that novelty scales down in dense or high-risk states
- use innovation to clarify the product, not merely to impress
- build trust through hierarchy, honest content, accessible contrast, and obvious controls
- treat tone, microcopy, and state behavior as part of the design system
- treat mobile hierarchy, reduced-motion behavior, and production resilience as part of the design system
- if one choice is loud, make the rest quieter
- if the screen carries high-trust workflows, take risks in composition, typography, or surfaces before taking risks in readability or affordance

## Landscape Scan

Before choosing a direction, identify:

- the strongest incumbent in the category
- the most premium adjacent reference
- the most distinctive outlier worth learning from

Then write down:

- category conventions to keep
- category conventions to break
- which reference is setting the distinctiveness bar
- which reference is setting the trust or inclusion bar
- the proof object the category expects
- the state or failure mode the category handles badly today
- one sentence answering: why this should not look like category median

## Experience Resilience

Before calling a direction excellent, explain:

- how the first impression survives mobile
- how the signature move scales down on dense or small screens
- what happens under reduced motion
- what happens when data is stale, loading, uncertain, or unavailable
- what happens when the user is stressed, new, distracted, or low-confidence

If the direction depends on perfect conditions to feel good, it is not yet award-caliber.

## Scenario Overlays

Use these overlays on top of the chosen archetype whenever the product fits.

### Fintech Dashboard

- trust cues
  - auditability, precision, provenance, timestamps, risk disclosure
- proof model
  - real balances, portfolio logic, or transaction evidence above the fold
- state obligations
  - negative performance states, stale data, locked actions, compliance copy
- distinctiveness should come from
  - premium hierarchy and decision confidence, not neon trading theatrics

### AI Landing Page

- trust cues
  - product truth, privacy stance, latency or control cues, real output examples
- proof model
  - visible input/output transformation, workflow demo, or grounded use case
- state obligations
  - empty prompt, processing, uncertainty, safety boundary, fallback result
- distinctiveness should come from
  - product behavior and narrative staging, not generic glow and floating shards

### Health Onboarding

- trust cues
  - emotional reassurance, consent clarity, privacy sensitivity, step certainty
- proof model
  - progress framing, expert language, realistic next-step expectations
- state obligations
  - skip, save later, error recovery, sensitive disclosure, post-error reassurance
- distinctiveness should come from
  - calm guidance and humane pacing, not wellness cliches

### Ops Console

- trust cues
  - scan speed, alert semantics, clear role priority, keyboard-first behavior
- proof model
  - real status objects, meaningful thresholds, visible ownership or urgency
- state obligations
  - incident state, degraded state, ack or resolution flow, dense filter states
- distinctiveness should come from
  - operational confidence and crisp signal density, not decorative chrome

### Education Product

- trust cues
  - audience maturity fit, progress honesty, teacher versus learner clarity
- proof model
  - mastery indicators, lesson flow, progress narrative, outcome evidence
- state obligations
  - return later, partial progress, encouragement after failure, guardian or buyer trust
- distinctiveness should come from
  - motivating clarity and age-appropriate rhythm, not generic edtech friendliness

### B2B SaaS Marketing

- trust cues
  - clear positioning, proof modules, objection handling, implementation confidence
- proof model
  - product truth, customer evidence, before/after payoff, workflow specificity
- state obligations
  - navigation to proof, pricing uncertainty, CTA reassurance, integration concern
- distinctiveness should come from
  - category-breaking positioning and section rhythm, not generic hero-plus-grid SaaS

## Content Strategy

Before styling, define:

- core promise
- message ladder
- proof stack
- main objection to overcome
- why act now
- section sequence
- which content earns the hero
- which evidence closes the CTA

## Signature Moves

Signature moves are the one or two things a screen will be remembered for.

Good examples:

- asymmetric editorial hero with a disciplined baseline grid
- oversized numeric focal point with restrained supporting chrome
- warm paper-like surface treatment in an otherwise modern workflow tool
- charts treated like primary visual objects rather than filler widgets
- one dramatic product-reveal moment followed by calm, useful sections

Bad examples:

- every card has a gradient
- motion on every element
- multiple accent colors fighting for attention
- novelty without a clear task benefit
- ornamental glass or glow used as the whole visual idea

## Familiarity vs Differentiation Budget

Before refining a direction, write these down:

- what must stay familiar because the user should recognize it instantly
- what one thing is allowed to feel meaningfully new
- which surfaces may carry the bold move
- which surfaces must reduce or ban that move

Default rule:

- flagship and marketing surfaces can carry the strongest signature move
- onboarding and guided flows can use a softened version of that move
- forms, transactions, settings, and support surfaces should preserve system identity with lower novelty
- dense workflow, high-stakes, or repeated-use surfaces should bias toward clarity, scan speed, and trust over visible spectacle

## Boldness vs Gimmick

A bold move is valid only if it improves one of:

- task clarity
- hierarchy
- trust
- brand recall
- emotional tone

Treat it as a gimmick if it:

- competes with the primary task
- lowers legibility or contrast
- adds motion without teaching or reinforcing state
- introduces a second or third signature idea with no clear role
- looks impressive in isolation but weaker in day-to-day use

To keep boldness defensible, require:

- one named familiar baseline
- one named novelty move
- an explicit note on how the novelty scales across hero, workflow, and stressed states
- a rule that high-severity states inherit clarity first and signature styling second

## Banlist

Reject these unless the user explicitly asks for them:

- purple-on-white default startup gradients
- centered-everything hero composition
- 3-column feature grids with icon circles
- glassmorphism used as a substitute for hierarchy
- uniform pill radius on every element
- interchangeable SaaS card stacks with no focal idea
- decorative motion that delays reading or task completion
- hero stock art or synthetic illustration that says nothing specific
- fake charts or placeholder metrics used as empty decor

## Archetype 1: Editorial Precision

- mood
  - calm, premium, intelligent, assured
- best for
  - fintech
  - consulting
  - research
  - trust-heavy SaaS
  - premium B2B
- typography
  - disciplined UI sans
  - optional serif or high-contrast display face for hero headlines only
  - sharp scale jumps and clear role separation
- color
  - restrained neutrals with one controlled accent
  - high contrast
  - no muddy gradients
- layout
  - strict grid
  - large margins
  - one dominant story per screen
  - asymmetry only when it still feels measured
- hero composition
  - one strong focal claim or number with disciplined supporting context
- section cadence
  - hero, proof, deeper explanation, decisive close
- imagery and art direction
  - sparse, high-quality, purposeful; never filler
- microcopy stance
  - precise, confident, concise
- motion
  - subtle fades, lifts, and section reveals
  - no playful bounce
- trust cues
  - crisp labeling, quiet confidence, realistic numbers, sourceable claims
- proof model
  - focal number, evidence block, or product truth placed early
- state obligations
  - loading and empty states must feel composed, not padded
- signature moves
  - editorial type contrast
  - one confident focal region
- anti-patterns
  - card soup
  - overdecorated dashboards
  - too many type styles
  - noisy hero treatments
- prompt seed
  - Use editorial restraint and premium clarity. Lead with one dominant idea, use a strict hierarchy, keep the layout airy and confident, and make every element feel intentional. Favor refined neutrals, one accent color, and typography that feels authoritative without becoming cold.

## Archetype 2: Cinematic Narrative

- mood
  - immersive
  - modern
  - high-energy
  - polished
- best for
  - AI products
  - launches
  - innovation stories
  - creator tools
  - premium consumer experiences
- typography
  - expressive display headlines
  - compact supporting text
  - strong contrast between hero type and body text
- color
  - darker or richer base tone
  - luminous accents
  - controlled gradient lighting
  - glass or glow only when legibility stays strong
- layout
  - layered sections
  - dramatic hero moment
  - staggered reveals
  - clear structural grid underneath the drama
- hero composition
  - one stage-like reveal with unmistakable product framing
- section cadence
  - reveal, proof, capability, close
- imagery and art direction
  - immersive but specific to the product, never abstract for its own sake
- microcopy stance
  - bold but controlled, suggestive but still concrete
- motion
  - cinematic entrances
  - depth and pacing
  - no constant motion for its own sake
- trust cues
  - real product evidence must interrupt the atmosphere early
- proof model
  - input/output, device moment, workflow scene, or explicit product mechanism
- state obligations
  - reduced-motion and fallback states must still feel premium
- signature moves
  - one emotionally strong hero treatment
  - one depth cue or reveal moment
- anti-patterns
  - unreadable overlays
  - motion overload
  - chaotic stacking
  - theatrical effects that weaken usability
- prompt seed
  - Design a cinematic but usable screen. Use bold visual staging, a strong hero, and layered depth to create momentum, while keeping the structure easy to scan and the interactions obvious. Build tension with contrast, pacing, and spacing rather than clutter.

## Archetype 3: Warm Human

- mood
  - approachable
  - capable
  - reassuring
  - quietly delightful
- best for
  - health
  - education
  - onboarding
  - coaching
  - community
  - lower-anxiety workflows
- typography
  - rounded or humanist sans
  - generous line height
  - larger body text
  - softer hierarchy transitions
- color
  - warm neutrals
  - muted but confident accent color
  - accessible contrast
  - soft surfaces without pastel weakness
- layout
  - clear steps
  - fewer columns
  - generous breathing room
  - fast scan paths
- hero composition
  - a reassuring first question, promise, or guided next step
- section cadence
  - reassure, explain, guide, confirm
- imagery and art direction
  - gentle, specific, and credible; never sugary stock comfort
- microcopy stance
  - humane, plainspoken, confidence-building
- motion
  - reassuring state changes
  - gentle transitions
  - copy-led feedback
- trust cues
  - privacy clarity, emotional reassurance, obvious progress, obvious reversibility
- proof model
  - trusted expert framing, realistic benefits, clear progress or care model
- state obligations
  - post-error reassurance, save-later behavior, gentle recovery paths
- signature moves
  - clear emotional warmth without losing structure or trust
- anti-patterns
  - sterile enterprise severity
  - childish illustration overload
  - low-contrast pastels
  - excessive reassurance copy
- prompt seed
  - Design a screen that feels warm, capable, and human. Make the interface easy to understand on first glance, with clear steps, generous spacing, and a tone that reduces anxiety. Use friendly typography and calm color choices, but keep the structure disciplined and trustworthy.

## Archetype 4: Command Center

- mood
  - crisp
  - high-control
  - elite
  - power-user focused
- best for
  - dashboards
  - internal tools
  - ops
  - analytics
  - developer products
  - admin surfaces
- typography
  - compact sans
  - strong numeric clarity
  - occasional mono accent for dense data regions
- color
  - graphite
  - slate
  - white
  - precise status colors
  - one sharp brand accent
- layout
  - modular panes
  - dense but breathable
  - optimized for scanning and repeated use
  - no marketing-style hero inflation
- hero composition
  - top-level system state or most important decision object first
- section cadence
  - critical state, triage path, supporting detail, deeper drilldown
- imagery and art direction
  - data and status objects are the visuals
- microcopy stance
  - terse, exact, operational
- motion
  - nearly invisible
  - state feedback over flourish
  - fast utility-first transitions
- trust cues
  - alert semantics, timestamps, ownership, and role-aware prioritization
- proof model
  - live status, meaningful thresholds, or visible system state
- state obligations
  - degraded, critical, filtered, empty, and stale-data states must be explicit
- signature moves
  - dense clarity that still feels premium
  - data objects treated as first-class visuals
- anti-patterns
  - decorative imagery
  - bloated hero sections
  - inconsistent pane sizing
  - faux-minimal emptiness
- prompt seed
  - Design a command-center-style screen for power users. Prioritize speed, clarity, and dense information architecture without making the interface feel heavy. Use modular sections, precise status colors, and a layout that rewards scanning and repeated use.

## Weighted Review Rubric

Score each screen or variant from `0` to `10` on:

- task clarity and hierarchy - `25`
- system coherence - `20`
- interaction trust and usability - `20`
- brand distinctiveness - `15`
- visual craft and polish - `10`
- restraint and focus - `10`

Hard rules:

- any score below `7` on task clarity, system coherence, or interaction trust is a rejection
- distinctiveness should come from a named design move, not random novelty
- if the design is bold, confirm the boldness improves recall without slowing use
- if two candidates are close, keep the clearer one and borrow only one memorable move from the runner-up

## Category Leadership Gate

Reject the design as merely "good" rather than category-leading if:

- it could plausibly belong to any credible competitor
- the proof stack is weaker than the category baseline
- the most memorable thing is styling rather than product truth
- nothing remains in memory after a five-second glance and a five-second break
