---
name: van-clief-interpretable-context-methodology
description: "Knowledge base from \"Interpretable Context Methodology: Folder Structure as Agentic Architecture\" by Jake Van Clief and David McDermott (arXiv 2603.16021, 2026). Use when designing agent workspaces, folder structures, CLAUDE.md / CONTEXT.md hierarchies, stage contracts, factory vs product (reference vs working) context, deciding folders vs multi-agent frameworks, review gates, or the edit-source principle."
---

<!-- argument-hint: [topic, framework name, or chapter number] -->

# Interpretable Context Methodology: Folder Structure as Agentic Architecture
**Authors**: Jake Van Clief, David McDermott (Eduba / University of Edinburgh) | **Pages**: 21 (arXiv 2603.16021v2, 18 Mar 2026) | **Chapters**: 6 | **Generated**: 2026-11-10
**Source**: `~/senlik/assets/books/van-clief-interpretable-context-methodology.pdf` (+ `.txt`) · repo: github.com/RinDig/Interpretable-Context-Methodology-ICM (MIT)

## How to Use This Skill

- **Without arguments**: load the core frameworks below.
- **With a topic**: ask about `stage contract`, `layer 3`, `U-curve`, `edit-source`, `folders vs framework`; I read the matching chapter.
- **With a chapter**: ask for `ch03` (the protocol itself).
- **Browse**: ask "what chapters do you have?"

When you ask about a topic not covered below, I read the relevant chapter file before answering.

---

## Core Frameworks & Mental Models

**The thesis.** For workflows that are **sequential, reviewable, repeatable**, the folder structure replaces the multi-agent framework. One orchestrating agent reads the right files at the right moment; local scripts do everything mechanical. Sequencing = folder numbering. Context scoping = folder hierarchy. State = files on disk. Coordination = one folder's output is the next folder's input (Ch 1, Ch 3).

**Five design principles** (Ch 3):
1. **One stage, one job**: defined input -> transform -> defined output in its own folder.
2. **Plain text as the interface**: markdown and JSON only between stages.
3. **Layered context loading**: load only what this stage needs (prevention beats compression).
4. **Every output is an edit surface**: a human can edit any intermediate file; the next stage reads whatever is there.
5. **Configure the factory, not the product**: set voice, brand, rules once; every run reuses them.

**Five-layer context hierarchy** (Ch 3):
| L | File | ~Tokens | Answers |
|---|---|---|---|
| 0 | CLAUDE.md | 800 | Where am I? |
| 1 | CONTEXT.md (routing) | 300 | Where do I go? |
| 2 | stage CONTEXT.md (contract) | 200-500 | What do I do? |
| 3 | references/, _config/, shared/ | 500-2k | What rules apply? (factory, stable, internalize as constraints) |
| 4 | output/ of prior stage, user input | varies | What am I working with? (product, per run, process as input) |

Keep each stage at **2-8k tokens**; monolithic loading runs 30-50k and most of it is irrelevant. No agent reads everything.

**Layer 2 is the control point.** Every stage CONTEXT.md is a contract: **Inputs** (exact files and sections, tagged L3 or L4) / **Process** / **Outputs** (+ proposed **Verify**). Without the Inputs table the agent loads everything or guesses.

**Folder-briefed delegation** (Ch 4). The orchestrator builds sub-agent prompts from the stage contract and L3 files: the hierarchy is both the human's control surface and the model's orchestration logic.

**The U-curve** (Ch 4). Humans edit heavily at stage 1 (direction, ~92%), lightly in the middle (~30%, anchored by stage-1 direction + L3 rules), heavily at the last stage (alignment debugging, ~78%). Put review gates where the U peaks. Put the plan in an editable file before generating anything expensive.

**Fit test and its three nos** (Ch 5). Use folders unless you need tight agent-to-agent loops, many concurrent users, or AI-decided branching mid-pipeline. Observability is free (every state is a file); traceability is not yet.

**Multi-pass incremental compilation** (Ch 6). Each stage is a compiler pass; re-run only stages whose Inputs list a changed file.

**Edit the source, not the binary** (Ch 6). "Editing the output fixes this run. Editing the source fixes every future run." The same output edit three runs in a row = amend the contract or the reference file.

**Evidence caveat.** Practitioner data is self-reported (52-member invite-only community, 33 on the U-curve), one model family (Claude Opus/Sonnet 4.6), no controlled comparison vs monolithic prompting.

---

## Chapter Index

| # | Title | Key Frameworks |
|---|-------|----------------|
| [ch01](chapters/ch01-thesis-folder-replaces-framework.md) | Intro + conclusion: the folder replaces the framework | ICM, control-surface table |
| [ch02](chapters/ch02-lineage-unix-context-oversight.md) | Background: Unix, context engineering, oversight | McIlroy, Make, Parnas, write/select/compress/isolate, mixed-initiative |
| [ch03](chapters/ch03-protocol-five-layers-stage-contracts.md) | The protocol | 5 principles, 5 layers, factory vs product, stage contract |
| [ch04](chapters/ch04-implementations-u-curve.md) | Implementations | folder-briefed delegation, workspace-builder, U-curve |
| [ch05](chapters/ch05-fit-limits-observability.md) | Where it works / fails | fit test, glass box, scoping as quality lever |
| [ch06](chapters/ch06-compiler-debugging-edit-source.md) | Future directions | incremental compilation, provenance, Verify, edit-source |

## Topic Index

- **Audit file** → ch06
- **Breakpoints in markdown** → ch06
- **CLAUDE.md / CONTEXT.md** → ch03
- **Context engineering** → ch02, ch05
- **Delegation to sub-agents** → ch04
- **Edit-source principle** → ch06
- **EU AI Act / oversight** → ch02, ch05
- **Factory vs product (L3 vs L4)** → ch03
- **Folders vs framework** → ch01, ch05
- **Incremental re-run** → ch06
- **Lost in the middle / token budget** → ch02, ch03
- **MCP vs ICM** → ch02
- **Observability / traceability** → ch05, ch06
- **Stage contract / Inputs table** → ch03
- **U-shaped intervention** → ch04
- **Unix / Make / Parnas lineage** → ch02
- **Workspace-builder / cloning** → ch04

## Supporting Files

- [glossary.md](glossary.md): key terms
- [patterns.md](patterns.md): techniques and patterns
- [cheatsheet.md](cheatsheet.md): decision rules, thresholds, smells

---

## Scope & Limits

Covers the paper only (21 pp, 7 numbered sections folded into 6 chapters; references omitted). For applying it to Abdul's machine layout see `~/senlik/vault/ops/mac-folder-structure-proposal-2026-11.md`. Decode output (section map, handwriting prompts, infographic plan) lives in `decode/`.
