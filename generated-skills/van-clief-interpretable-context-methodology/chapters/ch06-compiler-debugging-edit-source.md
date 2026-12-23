# Chapter 6: Future Directions: Compilation, Semantic Debugging, Edit the Source

## Core Idea
An ICM workspace is a multi-pass incremental compiler for content; the next step is debugger-style traceability, and the long-term rule is to fix recurring problems in the source files (contracts, references), not in the output.

## Frameworks Introduced
- **ICM as multi-pass incremental compilation**: each stage is a pass reading the previous pass's intermediate representation. Re-run only what changed: script bad but research fine -> re-run stage 2 only; voice guide changed -> re-run only stages whose Inputs table loads it.
- **Semantic debugging, three proposals**:
  1. **Output provenance identifiers**: markers (GUIDs, section tags, comments) in stage output that point to the CONTEXT.md section or Layer 3 file that produced it. The source map of content.
  2. **Cross-stage trace verification**: add a **Verify** section to the stage contract (next to Inputs / Process / Outputs) naming earlier outputs to check and the criteria. Proto-debugger in production: an audit file that re-checks stage 3 against stage 2 timing, catching frame-count gaps, visual-density mismatches and pacing breaks at scene boundaries.
  3. **Breakpoints in markdown**: "after this instruction, show me the result before continuing"; turns one stage into verifiable sub-steps. Not yet built.
- **The edit-source principle**: "Editing the output fixes this run. Editing the source fixes every future run." Editing output is patching the binary; editing the contract or reference file fixes the compiler.
- **Diagnostic edits**: the same edit in the same stage three runs in a row is a signal to amend the contract or reference file. Proposed: track output edits across runs and suggest the source change.

## Key Concepts
- **Observability, not traceability**: ICM today shows everything but cannot point from a wrong phrase to its cause.
- **Inputs table as dependency graph**: a change to any listed file marks that stage's output possibly stale.
- **Creative exception**: some output edits add value no rule could generate; those stay as output edits.
- **Tool vs system**: a workspace only as good as its last human edit stays a tool; one that improves its own source files becomes a system that gets better with use.

## Mental Models
- Treat a repeated human correction as a bug report against the source.
- Before fixing output, ask: underspecified reference? wrong emphasis in the contract? upstream stage framed it wrong?
- Traceability is the prerequisite for self-improvement: you cannot fix a source you cannot trace to.

## Anti-patterns
- **Patching the binary forever**: hand-fixing the same flaw every run instead of amending the contract.
- **Full rebuilds**: re-running every stage when one input changed.

## Worked Example
Diagnostic edit loop: the reviewer tightens the opening paragraph of the script on three consecutive runs. Source fix: add "keep the opening under three sentences" to `02_script/CONTEXT.md`. The reviewer keeps softening a formal tone: add a stronger example of the target register to `_config/voice.md`. Next run needs neither edit.

## Key Takeaways
1. Re-run only the stages whose inputs changed.
2. Add a Verify section to contracts that must stay consistent with earlier stages.
3. Three identical output edits = change the source.
4. Embed lightweight provenance markers if you need to trace output to cause.

## Connects To
- **Ch 3**: the Inputs table is the dependency graph.
- **Ch 4**: final-stage alignment edits are the manual version of trace verification.
