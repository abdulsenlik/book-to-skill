# Chapter 4: Working Implementations and the U-Shaped Intervention Curve

## Core Idea
ICM runs in production on one Claude Code session (Opus 4.6 orchestrating, Sonnet 4.6 sub-agents), and practitioners intervene in a U-shape: heavy at the first stage (direction), light in the middle (constrained execution), heavy at the last (alignment debugging).

## Frameworks Introduced
- **Folder-driven delegation**: the orchestrator reads the stage CONTEXT.md and Layer 3 files to write its sub-agents' prompts. The hierarchy is both the human's control surface and the model's orchestration logic.
- **Script-to-animation pipeline**: 01_research (topic -> research doc) -> 02_script (research + voice guide -> script) -> 03_production (script + design rules -> animation spec + Remotion code).
- **Course deck pipeline (5 stages)**: extraction -> structural plan -> slide drafting -> visual spec -> assembly. Surface the structural plan as editable markdown before any slide exists: correct where correction is cheapest.
- **Workspace-builder**: a five-stage ICM workspace whose output is a new workspace: discovery -> stage mapping -> scaffolding -> questionnaire design -> validation.
- **The U-shaped intervention curve (Fig. 5)**: 30 of 33 practitioners report it. Stage 1 edits ~92% ("almost always"), stage 2 ~30%, stage 3 ~78%.

## Key Concepts
- **Directional editing (stage 1)**: creative judgment; narrowing broad possibilities to one angle.
- **Alignment editing (final stage)**: closer to debugging; tracing why output drifted from earlier decisions.
- **Anchored middle**: middle stages sit between the stage-1 direction and the Layer 3 constraints, so they have little room to go wrong and get trusted.
- **Model-agnostic protocol**: specifies folders, file formats and naming, not model features. Only tested on one model family.
- **Workspace duplication**: practitioners copy a working workspace and retarget its prompts rather than building from scratch.

## Mental Models
- Spend human attention at the two ends of a pipeline; trust the anchored middle.
- Put the highest-leverage decision (the structural plan) in a file before anything expensive is generated from it.
- Clone a working workspace before you build a new one.

## Anti-patterns
- **Reviewing every stage equally**: wastes attention on the anchored middle.
- **Generating before the plan is approved**: errors in the plan propagate to every downstream stage.

## Worked Example
Script-to-animation, one run: user writes a topic brief -> stage 1 writes `01_research/output/research.md` -> human cuts a weak angle (heavy edit) -> stage 2 reads it plus `_config/voice.md`, writes `script_draft.md` -> human trims a long line (light edit) -> stage 3 reads the script plus design guidelines, writes animation spec + Remotion code -> human fixes frame timing that drifted from the script (heavy alignment edit). Three non-coders used the workspace-builder to produce ten-minute animated videos with no developer help.

## Key Takeaways
1. One orchestrator + folder-briefed sub-agents is a real production pattern, not theory.
2. Expect and plan for the U: review gates at the first and last stage matter most.
3. Plain-text CONTEXT.md files let non-developers change behavior ("keep scripts under 90 seconds").
4. Evidence is self-reported from a 52-member invite-only community: treat as practitioner signal, not measurement.

## Connects To
- **Ch 3**: the tree and contracts these pipelines run on.
- **Ch 6**: final-stage alignment work is what semantic debugging tooling would automate.
