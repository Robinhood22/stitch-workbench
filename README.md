# Stitch Design Director

Stitch Design Director helps Codex behave more like a design director than a Stitch tool wrapper.

The plugin is built around one belief: a strong screen comes from a strong direction. Instead of jumping straight into generation, it pushes Codex to compare real design theses, choose a winner, lock the system into `DESIGN.md`, and carry that decision all the way into implementation and review.

## What It Does

- turns vague product ideas into 2-3 serious design directions
- uses category benchmarks, trust cues, proof strategy, and risk profile before styling
- syncs the winning direction into `DESIGN.md`
- improves Stitch generation, variants, review, and handoff to code
- keeps local screen references in `.stitch/`

## Quickstart

If you are starting from scratch:

1. Use `$stitch` and say: `I have a rough product idea. Give me 2-3 serious design directions and pick the strongest one.`
2. Ask `$stitch-design-system` to lock the winner into `DESIGN.md`.
3. Ask `$stitch` or `$stitch-prompt` to generate the first Stitch screen from that direction.
4. Ask `$stitch-review` to rank variants or tighten the result.
5. Ask `$stitch-sync` to pull the winning screen into the repo.
6. Ask `$stitch-to-code` to carry the system into implementation.

If you already have a Stitch project:

1. Use `$stitch` and ask it to inspect Stitch readiness and list the project or screen you care about.
2. Use `$stitch-sync` to bring the screen HTML and screenshot into `.stitch/`.
3. Use `$stitch-review` to score the current design.
4. Use `$stitch-to-code` to turn the winning direction into local UI work.

## First-Run Decision Tree

- If Stitch auth is not ready:
  fix the global Codex Stitch MCP config first. Do not start design work until the readiness check passes.
- If you already have a project but no clear design direction:
  start with `$stitch` and ask for design directions before editing screens.
- If you already have a strong design system:
  start with `$stitch-design-system` to refine or sync `DESIGN.md`.
- If you already have a winning screen and want implementation:
  start with `$stitch-sync`, then use `$stitch-to-code`.
- If the output looks polished but generic:
  use `$stitch-review` to score category leadership, trust, and differentiation before regenerating.

## Core Skills

- `$stitch`: start here, route the work, and enforce the premium design flow
- `$stitch-design-system`: define the system, trust model, and surface rules
- `$stitch-prompt`: turn vague requests into a real concept brief
- `$stitch-sync`: pull Stitch assets and metadata into the repo
- `$stitch-to-code`: preserve the winning design direction during implementation
- `$stitch-review`: score design quality, fidelity, and category leadership

## Design Standard

This plugin is intentionally opinionated:

- compare directions before polishing details
- keep one dominant thesis and one clear proof strategy
- decide what stays familiar before deciding what gets bold
- let high-trust and repeated-use screens win on clarity, confidence, and control
- preserve the winning system during implementation instead of sanding it down into generic UI

## Validation Workflow

Use the plugin like a design schema, not a one-shot prompt helper:

1. Start with `$stitch` or `$stitch-prompt` to produce 2-3 serious directions.
2. Use the benchmark classes in [design-validation-protocol.md](/Users/eacioban/Downloads/untitled%20folder/stitch-workbench/references/design-validation-protocol.md).
3. Lock the winning system into `DESIGN.md`.
4. Use `$stitch-review` to score the result against jury bar, category bar, safety bar, and implementation bar.
5. Record the run in [evaluations/README.md](/Users/eacioban/Downloads/untitled%20folder/stitch-workbench/evaluations/README.md) when you want a repeatable benchmark artifact.
6. Only then treat the direction as ready for sync or code handoff.

This is the difference between “looks good” and “holds up like a top-tier product system.”

## References

- official Stitch MCP docs: <https://stitch.withgoogle.com/docs/mcp>
- repo quickstart and workflow docs live here in the plugin repo
