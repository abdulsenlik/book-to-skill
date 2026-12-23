# Chapter 3: The Protocol: Five Principles, Five Layers, Stage Contracts

## Core Idea
An ICM workspace is a folder whose hierarchy decides what the agent reads at each stage: layers 0-2 route, layer 3 is the stable factory, layer 4 is the per-run product, and each stage's CONTEXT.md is a contract naming exactly which files to load.

## Frameworks Introduced
- **The five design principles**:
  1. **One stage, one job**: each stage reads a defined input, transforms it, writes a defined output to its own folder.
  2. **Plain text as the interface**: stages talk through markdown and JSON only. No binaries, no databases.
  3. **Layered context loading**: load only what this stage needs; keep reference and working material structurally apart.
  4. **Every output is an edit surface**: a human can open, edit and save any intermediate file before the next stage runs.
  5. **Configure the factory, not the product**: set preferences, brand, voice once; every run reuses them.
- **The five-layer context hierarchy (Fig. 1)**:

| Layer | File | Size | Question it answers |
|---|---|---|---|
| 0 | CLAUDE.md (global identity) | ~800 tok | Where am I? |
| 1 | CONTEXT.md (workspace routing) | ~300 tok | Where do I go? |
| 2 | stage CONTEXT.md (contract) | 200-500 tok | What do I do? |
| 3 | reference material (factory) | 500-2k tok | What rules apply? |
| 4 | working artifacts (product) | varies | What am I working with? |

- **Factory vs product (Table 2)**: Layer 3 does not change between runs, lives in `references/`, `_config/`, `shared/`, is configured once at setup, and should be *internalized as constraints* (the recipe). Layer 4 changes every run, lives in `output/`, is produced during execution, and should be *processed as input* (the ingredients).
- **Stage contract**: Inputs / Process / Outputs in the stage's CONTEXT.md. The Inputs table names files AND which sections are relevant, tagged Layer 3 or Layer 4.
- **Recursive routing**: big reference collections get their own CONTEXT.md, the Layer 1 pattern applied inside Layer 3.

## Key Concepts
- **Layer 2 is the control point**: without the Inputs table the agent either loads everything or guesses.
- **Filesystem as framework**: sequencing = folder numbering; context scoping = hierarchy; state = files on disk; coordination = one folder's output is the next folder's input.
- **Per-stage budget**: layers 0-2 ~1,300-1,600 tok; total per stage 2,000-8,000 tok. Monolithic loading hits 30,000-50,000 tok (Fig. 3: ~4.9k / 5.5k / 5.6k per stage vs ~42k monolithic).
- **Worse is better (Gabriel)**: simple-to-implement systems survive and spread.
- **Everything is a file (Plan 9)**: all state, context and instructions live in one folder namespace.
- **Literate programming (Knuth)**: the instruction file and the documentation are the same artifact; the workspace documents itself.
- **Portability**: a workspace can be copied, git-committed, zipped, synced. Infrastructure as code for AI workflows.

## Mental Models
- No agent reads everything. A renderer may need only layers 0-2; a writer reads down to 4.
- Think of Layer 3 as the recipe and Layer 4 as the ingredients; mixing them forces the model to sort them itself.
- Handing a workspace to a client is copying a folder.

## Anti-patterns
- **Undifferentiated context**: rules and per-run input in one blob; the model must guess which constrains and which to transform.
- **Contract-less stages**: no Inputs table means unscoped, unauditable context selection.
- **Monolithic prompt**: ~80% of tokens irrelevant to the current step.

## Worked Example
Typical workspace tree (Fig. 2):
```
workspace/
  CLAUDE.md                 L0
  CONTEXT.md                L1
  stages/
    01_research/  CONTEXT.md L2 · references/ L3 · output/ L4
    02_script/    CONTEXT.md L2 · references/ L3 · output/ L4
    03_production/CONTEXT.md L2 · references/ L3 · output/ L4
  _config/                  L3
  shared/                   L3
  setup/questionnaire.md
```
Stage contract for 02_script:
```
## Inputs
- Layer 4 (working): ../01_research/output/
- Layer 3 (reference): ../../_config/voice.md
- Layer 3 (reference): references/structure.md
## Process
Write a script based on the research output. Follow structure.md. Match voice.md.
## Outputs
- script_draft.md -> output/
```
If a human edits `01_research/output/` before stage 02 runs, stage 02 reads the edited version.

## Key Takeaways
1. Number folders to encode order; folder walls enforce separation of concerns.
2. Every stage gets a CONTEXT.md with Inputs (tagged L3/L4), Process, Outputs.
3. Keep stable rules (L3) physically separate from per-run material (L4).
4. Budget 2-8k tokens per stage; if a stage needs 30k+, split it.
5. Set the factory up once (questionnaire); then only feed it product.

## Connects To
- **Ch 4**: the script-to-animation workspace is this tree, running.
- **Ch 6**: a stage's Inputs table doubles as a dependency graph for incremental re-runs.
