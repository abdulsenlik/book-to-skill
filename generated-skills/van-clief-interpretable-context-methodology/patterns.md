# Patterns: Interpretable Context Methodology

## Numbered Stage Folders
**When to use**: any sequential, human-reviewed, repeatable workflow.
**How**: `stages/01_<verb>/`, `02_<verb>/` ... each with `CONTEXT.md`, `references/`, `output/`. Numbering = execution order; reorder by renaming.
**Trade-offs**: no automated branching, retry or concurrency.

## Stage Contract (Inputs / Process / Outputs / Verify)
**When to use**: every stage.
**How**: Inputs lists exact files, tagged Layer 3 (reference) or Layer 4 (working), and which sections matter. Process is a few imperative lines. Outputs names files written to `output/`. Optional Verify names earlier outputs to cross-check and criteria.
**Trade-offs**: needs upkeep when files move; pays back in auditable, scoped context.

## Factory / Product Split
**When to use**: anything that runs more than once.
**How**: stable rules in `_config/`, `shared/`, `references/` (set via `setup/questionnaire.md` once); per-run material only in `output/`.
**Trade-offs**: up-front setup cost; drift if the factory is edited mid-run.

## Layered Context Loading
**When to use**: whenever a single prompt would exceed ~8k tokens.
**How**: L0 identity -> L1 routing -> L2 contract -> L3 scoped references -> L4 working input. No agent reads everything.
**Trade-offs**: an agent can miss context the contract forgot to list.

## Recursive Routing
**When to use**: a reference collection too large to load whole.
**How**: put a CONTEXT.md inside it that routes to the right sub-file.
**Trade-offs**: another file to keep current.

## Folder-Briefed Delegation
**When to use**: the orchestrator needs sub-agents inside a stage.
**How**: the orchestrator reads the stage contract and L3 files and builds each sub-agent prompt from them.
**Trade-offs**: sub-agents inherit any gap in the contract.

## Review Gate at Stage Boundaries
**When to use**: between every stage; weighted to first and last.
**How**: human opens `output/`, edits in place, then the next stage runs on whatever is there.
**Trade-offs**: human latency; sequential by design.

## Plan-as-File Before Generation
**When to use**: an early decision (structural plan, outline) determines everything downstream.
**How**: make that decision its own stage with an editable markdown output before any expensive generation.
**Trade-offs**: one more stage.

## Incremental Re-run
**When to use**: one input or reference changed.
**How**: re-run only stages whose Inputs table lists the changed file.
**Trade-offs**: manual today; dependency tracking is implicit.

## Audit File (Cross-Stage Verification)
**When to use**: final output must stay aligned with an earlier stage (e.g. animation timing vs script).
**How**: a file instructing the agent to trace back from the final spec to the earlier output, re-verify each item, flag mismatches.
**Trade-offs**: extra tokens; catches consistent error classes well.

## Edit-Source Loop
**When to use**: the same output edit happens in the same stage three runs in a row.
**How**: turn it into a contract line or a stronger reference example.
**Trade-offs**: creative one-off edits should stay output edits.

## Clone and Retarget
**When to use**: a new format close to an existing workspace.
**How**: copy the folder, rewrite stage prompts, run.
**Trade-offs**: inherited assumptions may not fit.
