# Chapter 1: Introduction and Conclusion: The Folder Replaces the Framework

## Core Idea
For workflows that are sequential, human-reviewed and repeatable, you do not need a multi-agent framework: one orchestrating agent reading the right files at the right moment does the job, and the folder structure is the orchestration logic.

## Frameworks Introduced
- **Interpretable Context Methodology (ICM)**: orchestrate AI agent workflows with folder structure, markdown files and local scripts instead of framework code. (Earlier drafts called it Model Workspace Protocol, MWP.)
  - When to use: the workflow is sequential (step 2 follows step 1), reviewable (a human should check each step), and repeatable (same pipeline, new input each run).
  - How: numbered folders = stages; a markdown file per stage tells the one agent what role to play; local scripts do anything mechanical (fetching, moving files, formatting, sending email).
- **Control-surface comparison (Table 1)**: score any orchestration choice on 10 dimensions. ICM wins on the first six, frameworks win on the last four (see Reference table below).

## Key Concepts
- **Control surface**: the thing you edit to change system behavior. Framework = code; ICM = folders and markdown.
- **Orchestrating agent**: the single agent that reads the folder tree and, if it delegates, uses the same tree to brief sub-agents.
- **Local scripts**: the non-AI layer. Anything deterministic belongs here, not in a prompt.
- **Going backward before going forward**: the authors' framing; 1970s Unix and 1980s compiler principles solve 2020s agent orchestration.

## Mental Models
- Think of ICM as "Unix pipes for context": one job per program, output of one is input of the next, plain text between them.
- Use a framework when agents must talk to each other in tight loops; use folders when a human sits between every step.
- The simplest viable architecture already exists on every computer: the filesystem.

## Anti-patterns
- **Framework for a sequential problem**: you pay engineering overhead (redeploys, abstractions, developer dependency) for a coordination problem that does not exist.
- **AI for mechanical work**: if a script can do it, a model should not.

## Worked Example
Table 1, compressed:

| Dimension | Framework | ICM |
|---|---|---|
| Change stage order | edit orchestration code, redeploy | rename or reorder folders |
| Modify a prompt | edit agent config in code | edit a markdown file |
| Add or remove a stage | new agent class, update orchestrator | add or delete a folder |
| Inspect intermediate state | add logging, build dashboard | open the folder, read the files |
| Hand off to another person | document env, deps, setup | copy the folder |
| Who can make changes | developer | anyone with a text editor |
| Error recovery mid-pipeline | built-in retry, fallback | manual re-run of the failed stage |
| Conditional branching | programmatic routing | human decides between stages |
| Concurrent execution | native parallel coordination | sequential by design |
| External services | API calls, auth management | local scripts or MCP connections |

## Key Takeaways
1. Test the three-word gate first: sequential, reviewable, repeatable. All three true means folders beat a framework.
2. One agent + the right files beats N agents + coordination code for this class of work.
3. Put mechanical steps in scripts; reserve the model for judgment.
4. The tradeoff is deliberate: you give up automated retry, branching and concurrency to gain inspectability, editability and portability.

## Connects To
- **Ch 2**: the Unix, Make and compiler lineage this thesis rests on.
- **Ch 3**: the five-layer hierarchy that makes "the right files at the right moment" concrete.
- **Ch 5**: the honest list of where this thesis fails.
