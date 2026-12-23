# 01: Production and story
## Core idea
Resolve creative and logical uncertainty before using image quotas or paid video seconds.

## Frameworks and methods
### One director, specialized tools
The user communicates with one lead agent. The lead develops story, shots, prompts, review, and editing; an image tool creates references and frames; a video tool animates them. The article uses Claude/Codex, Seedance, FFmpeg, and Python, but the responsibilities matter more than the brands. Reuse installed tools rather than building a new orchestration system.

### Story logic audit
1. State the intended message in one sentence.
2. Put the most compelling visual early; identify its actual timestamp.
3. For each turn ask: Why does this happen? Where did that object come from? Can the character reach it? Would this reaction make sense under the story's rules?
4. Write problem, solution, reaction. Sequence observers' responses instead of making everyone move together.
5. Reduce risky actions and continuity demands before committing to shots.
6. Present the story for approval; preserve approvals already supplied.

### Fresh-view review
Give a reviewer only the finalized story and criteria, without explanatory conversation. If they need private backstory to understand it, the film has not communicated that information. Record uncertainty rather than fabricating defects.

## Reusable story review prompt
> Read this shot-by-shot story as a first-time viewer. First describe the story you understood and its one-sentence meaning. Then identify causal gaps, unclear object origins, physical impossibilities, a weak opening, unnatural simultaneous reactions, and actions likely to be difficult for video generation. For each issue give shot number, problem, and a concrete simplification. Label uncertain findings as possible. Finish with PASS or FAIL. Review only; do not edit the production files.

## Optional four-role workflow
| Role | Responsibility |
|---|---|
| Producer | Makes artifacts and coordinates stages |
| Reviewer | Checks artifacts independently; records PASS/FAIL |
| Supervisor | Compares artifacts to a written requirements checklist |
| Preference proxy | Resolves choices only within explicit delegated authority |

When enabled, hand each stage from producer to reviewer to supervisor. Escalate unresolved choices to the authorized decision maker. Record decisions, reasons, confidence, and cost. Do not treat a proxy's guess as approval to spend.

## Worked example
A character unexpectedly retrieves a cup. The logic audit asks where it came from and whether it is reachable. Place it visibly within reach before the action, or rewrite the action. This avoids discovering an appearing prop after animation.

## Anti-patterns
- Generating frames while the story is still undecided: changes propagate into expensive assets.
- Using the director's explanation to help the reviewer understand: masks audience confusion.
- Creating many agents for a small task by default: adds coordination without necessary benefit.

## Key takeaways
Keep one project folder, version assets, write requirements once, and maintain a simple spending record. Reserve human judgment for creative preferences and actual motion/sound where tools cannot inspect them.

## Connects to
[Shot design](ch02-shots-frames.md) makes the story depictable; [generation preflight](ch03-prompts-generation.md) applies the same cheap-first audit to paid work.
