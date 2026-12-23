# Chapter 5: Where It Works, Where It Fails, Observability as a Side Effect

## Core Idea
ICM fits sequential, reviewable, repeatable pipelines and fails on real-time agent chatter, high concurrency and automated branching; its best property, observability, was never designed: every intermediate state is a readable file.

## Frameworks Introduced
- **The fit test**: sequential + reviewable + repeatable -> ICM gives full orchestration with no framework code, no server, no developer for daily operation.
- **The three failure zones**:
  - Real-time multi-agent collaboration (tight message loops): file handoffs are too slow; use AutoGen-style frameworks.
  - High concurrency (many users, one pipeline): needs queues and state isolation; ICM is local-first.
  - Automated mid-pipeline branching: a human can pick stage 3a vs 3b, but automating it turns ICM into a framework.
- **Glass-box workflow**: interpretable by construction (Rudin); there is nothing to explain because nothing was hidden.
- **Amershi guidelines mapped**: stage contracts = "make clear what the system can do"; markdown = "support efficient correction"; review gates = "support efficient dismissal".
- **Context scoping changes the task**: the same model behaves differently because it receives different context; capabilities stay fixed, available information changes.

## Key Concepts
- **Observability vs traceability**: you can see every output (observability) but cannot yet map an output phrase back to its cause (traceability, Ch 6).
- **Structure as a quality lever**: tightly scoped stages (clear instructions, limited references, specific output format) produce more consistent results than broad ones; how context is bounded may matter as much as what it says.
- **Regulatory alignment**: staged review, audit trails and intervention points are a byproduct; whether that equals EU AI Act compliance is a legal question left open.

## Mental Models
- If you cannot run the pipeline without producing inspectable artifacts, you have audit trails for free.
- Ask "what does this stage NOT need to see?" as often as "what does it need?"
- Bigger context windows weaken the token argument but not the human-interaction argument (observability, editability, gates).

## Anti-patterns
- **Forcing ICM onto concurrency or branching problems**: you rebuild the framework you avoided.
- **Broad-context stages**: open-ended instructions + huge references + loose output spec = inconsistent results.

## Key Takeaways
1. Run the fit test before choosing folders over a framework.
2. Three hard nos: tight agent loops, concurrent users, automated branching.
3. Scope each stage tightly; consistency follows structure.
4. Open questions: cross-model generality, whether large windows make scoping moot, whether order within a layer matters.

## Connects To
- **Ch 1**: Table 1's last four rows are this chapter's failure zones.
- **Ch 6**: closing the observability -> traceability gap.
