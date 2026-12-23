# Abdul's reusable playbook extension

This branch adds `skills/strategy-playbook/` alongside the existing converter. The source acquisition and document extraction tools remain in their existing lanes. The new skill captures decision procedures and test cards, with full source coverage recorded.

## Use

- `/strategy-playbook extract <source>`
- `/strategy-playbook audit <strategy>`
- `/strategy-playbook apply <playbook> to <product>`
- `/strategy-playbook review <experiment>`

Read `generated-skills/README.md` to find the existing synthesized book/document skills. Read `generated-skills/manifest.json` for source-relative paths and SHA-256 hashes. Refresh after a book workflow with `python3 tools/sync_generated_skills.py`. The importer preserves hand-edited snapshots and reports conflicts. Raw text and visual/source lanes are excluded. Removed source files are reported as stale and retained for explicit review.

## Event-driven maintenance

The optional `skills/strategy-playbook/scripts/workflow_hook.py` is a UserPromptSubmit command hook. Register its Python invocation in the host's existing hooks list. It injects a reminder for matching reusable-source requests, including the closeout checklist. It emits no output for unrelated or malformed prompts. Existing hooks remain in place.

The agent performs the experience review and repository update as part of closeout. It records a reason when no rule change is justified. A hook reminder does not by itself prove that a future agent completed the work. Host trust/reload can be required to activate the hook.

The source adapters exercised so far are YouTube captions and previously generated book/document skills. Add Reddit/X or other specialized adapters after actual use demonstrates their requirements.

## Retrieval for Grok and other agents

Load the catalog first, select one matching skill, then load the named reference or chapter. Return source and evidence location with the answer. Use the fixtures in `skills/strategy-playbook/references/retrieval-checks.md` to test routing. No improvement in a live Grok bot has been measured.
