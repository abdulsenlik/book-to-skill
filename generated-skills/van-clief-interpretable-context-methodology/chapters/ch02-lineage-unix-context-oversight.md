# Chapter 2: Background: Unix, Context Engineering, Human Oversight

## Core Idea
Agent orchestration is, at its core, a problem of modular decomposition, clean interfaces and readable intermediate representations, problems Unix, Make, Parnas and the human-automation literature solved decades ago.

## Frameworks Introduced
- **McIlroy's Unix principles (1978)**: do one thing well; every program's output becomes another's input; text streams are the universal interface.
- **Raymond's rules**: Modularity (simple parts, clean interfaces), Transparency (design for visibility), Composition (design to be connected).
- **Pipe-and-filter (Shaw and Garlan)**: independent components reading inputs and writing outputs; any one can be replaced, inspected or tested alone.
- **Make (Feldman, 1979)**: files are both the artifacts of work AND the coordination mechanism; no separate orchestration layer when the filesystem tracks what was produced.
- **Information hiding (Parnas, 1972)**: decompose by what each module hides, so modules change independently.
- **Separation of concerns (Dijkstra)**: address one thing at a time.
- **Context engineering (Karpathy, 2025)**: filling the context window with the right instructions, knowledge, memory, tools and prior outputs, not just writing one prompt.
- **Lance Martin's four strategies**: write (author instructions), select (choose relevant context), compress (cut token waste), isolate (keep unrelated context apart).
- **Mixed-initiative principles (Horvitz)**: users invoke, adjust and terminate automation at natural breakpoints; state visible, actions reversible.
- **Misuse / disuse (Parasuraman and Riley)**: opaque automation gets trusted blindly or abandoned; both come from not seeing what happened between input and output.
- **Interpretable by construction (Rudin)**: build systems that need no post-hoc explanation.

## Key Concepts
- **Lost in the middle (Liu et al.)**: LLMs do worse on information buried in the middle of long contexts; irrelevant material degrades performance on relevant material.
- **Prevention over compression**: prompt compression can cut tokens ~20x (Jiang et al.), but not loading irrelevant context at all is simpler.
- **ICM vs MCP**: MCP standardizes how a model reaches tools and data; ICM structures what context the agent gets per stage. Complementary layers.
- **Tool-definition bloat**: loading every tool definition up front slows agents and raises cost; ICM scopes tools per stage.
- **Human-in / on-the-loop / in-command**: EU AI Act oversight modes; staged review points and audit trails map onto them.

## Mental Models
- Use Make's insight: if the files on disk already say what is done and what depends on what, you have an orchestrator.
- Think of trust as a function of visibility: you cannot calibrate trust in a step you cannot see.
- Treat context like memory on a PDP-11: scarce, so every token must earn its place.

## Anti-patterns
- **Monolithic context**: dumping every stage's instructions and references into one window invites lost-in-the-middle degradation.
- **Opaque pipelines**: produce either blind trust or abandonment.

## Key Takeaways
1. Every ICM rule is borrowed; the novelty is applying it to context delivery.
2. The cheapest context optimization is not loading the context.
3. Visibility is the precondition for both trust and control.
4. MCP and ICM stack: tools via MCP, scoping via folders.

## Connects To
- **Ch 3**: each design principle cites one of these sources.
- **Ch 6**: multi-pass compilation, the closest analogy, gets its full treatment there.
