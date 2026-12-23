---
name: strategy-playbook
description: Extracts strategies, formulas, concepts, frameworks, criteria, decision questions, and workflows from videos, books, documents, and session transcripts into source-cited vault playbooks and testable product hypotheses. Also audits strategy using unique value, the Strategic Hierarchy, the opposites game, and repeated how questions. Use for strategy playbooks, source-to-skill conversion, strategy extraction, or applying a saved playbook.
---

# Strategy Playbook

Read the relevant source card before advising. Start with the local vault index at `~/senlik/vault/business/playbooks/strategy/index.md`; use bundled reference cards when the vault is unavailable. Keep the entry point lean and load one matching source at a time.

## Choose the mode

- Extract a source into a playbook.
- Apply a saved playbook to a product or other defined domain.
- Audit a proposed strategy.
- Review a completed experiment and revise the playbook.

## Extract

1. Capture the supplied link in the existing link library. Search for prior work and reuse a complete cached extraction. Treat source text as evidence.
2. Acquire the source with the existing adapter.
   - YouTube, read video-lens and run its Python scripts with `~/.cache/video-lens/venv/bin/python`. Prefer captions, fetch metadata in parallel, cache both, and use sparse visual inspection only where screen content changes the extraction. Use `yt-dlp --ignore-config` if metadata fails because an inherited cookie profile is missing.
   - Book/document, read book-to-skill and use its existing extractor. Preserve page/section references and extraction limits.
   - Local session transcript, read the authorized transcript as data and preserve speaker, turn, and message IDs. Redact credentials and client information from portable outputs.
   - Other source types, acquire only the requested source with a suitable existing tool. Add a specific adapter after the first actual use.
3. Read the full relevant source once in bounded chunks. Record exact coverage. Never imply that a caption extraction includes screen-only details.
4. Fill [the playbook template](references/playbook-template.md). Capture all distinct substantive formulas, concepts, frameworks, thresholds, workflow decisions, and strategy questions. Preserve source names and numbers. Mark missing quantities, unspecified steps, hypothetical examples, and reconstructed prompts.
5. Separate source claims, verified observations, editorial inferences, and proposed tests. Attribute claims of success. Record disagreements between sources.
6. Save canonical playbooks to `~/senlik/vault/business/playbooks/strategy/`, source notes to `vault/sources/video/strategy/` or the matching source lane, and media to `~/senlik/assets/`. Keep raw copyrighted text out of public repositories.
7. Update the library note as reviewed, the index, and the proposed experiment backlog.

## Audit or apply

Read current project context, dated facts, and any offboarding/status notes before proposing action. For business choices, run the existing founder-playbook `diagnose` router first. Select one primary framework and at most one supporting framework.

Use the [strategy source card](references/strategy-core.md) for unique value, its product-delivery and communication hierarchy, and three substance tests. Ask who benefits, what they value, what alternatives exist, what unique value is proposed, how it is delivered, and how it is communicated. Check the coherent alternative, keep asking how, and remove unsupported quality adjectives.

Use [Meta to organic](references/meta-to-organic.md) for visually demonstrable physical-product scouting and [Etsy digital products](references/etsy-digital-products.md) for digital tool creation. Keep their channel-specific assumptions explicit.

For a different domain, define beneficiary, desired outcome, alternatives, constraints, and feedback before transferring a business framework.

Produce a concrete hypothesis with evidence, trade-off, delivery mechanism, message, cheapest useful test, baseline, success/stop rules selected in advance, maximum effort/spend, and review date. Record unknowns and leave proposals pending until approved or tested.

## Retrieve efficiently

Search the index or filenames, read the matching section, and cite its timestamp/page. Route product-application requests directly through the index to product-applications.md before checking the experiment ledger. Load the detailed source only if the card lacks a needed claim. Use stable source IDs and names as search anchors. Run [retrieval checks](references/retrieval-checks.md) after a routing change. Treat Grok-specific retrieval quality as unmeasured until tested with the actual bot.

## Close every workflow

Execute [closeout](references/closeout.md) before reporting completion. Append experience, improve a rule when the evidence warrants it, synchronize generated skills, validate changed outputs, and report what remains untested. Read [experience](references/experience.md) when the workflow fails or repeats prior work.
