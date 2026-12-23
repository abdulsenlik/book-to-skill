# Cheatsheet: Interpretable Context Methodology

## Folders or framework?
- Sequential AND reviewable AND repeatable -> folders (ICM).
- Agents must message each other in tight loops -> framework.
- Many concurrent users on one pipeline -> framework / real infra.
- Branching decided by AI mid-pipeline -> framework (or human picks the branch between stages and stay ICM).

## Decision rules
| When | Do | Because |
|---|---|---|
| A step is deterministic | write a local script | models are for judgment |
| A stage context passes ~8k tokens | split the stage or scope references | lost-in-the-middle |
| A file never changes between runs | put it in `_config/` / `references/` (L3) | internalize as constraint |
| A file changes every run | it belongs in `output/` (L4) | process as input |
| An early decision steers everything | make it its own stage with an editable file | cheapest point to correct |
| Same edit in same stage 3 runs running | amend the contract or reference | edit source, not binary |
| One input changed | re-run only stages that list it | incremental compilation |
| Final output must match an earlier stage | add a Verify section / audit file | proto-debugger |
| Need a new workspace | clone the closest one first | duplication beats scratch |

## Thresholds
- L0 ~800 tok · L1 ~300 · L2 200-500 · L3 500-2k · L4 varies.
- L0-L2 combined ~1,300-1,600 tok.
- Healthy stage total: 2,000-8,000 tok. Monolithic: 30-50k (~42k measured).
- U-curve: stage 1 ~92% edited, middle ~30%, last ~78% (30/33 practitioners, self-report).

## Where to spend human attention
- First stage: direction (creative judgment).
- Middle: skim; it is anchored.
- Last stage: alignment (debugging back to source).

## Tells and smells
- Agent "reads everything" -> missing Inputs table.
- Rules and raw input in one file -> factory/product mixed.
- Hand-fixing the same thing weekly -> patching the binary.
- Can't say why a phrase appeared -> no provenance; add markers or a Verify step.
- Handing off needs a setup doc -> it is not a portable workspace yet.
