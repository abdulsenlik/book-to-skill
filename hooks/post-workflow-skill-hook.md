# Post-Workflow Self-Improvement Hook

Goal: Every time a workflow is used, capture whether it should become a reusable skill and let the next agent improve it from real execution.

## Hook Trigger
Run at the end of any non-trivial workflow (research, extraction, store build, audit, coding pipeline).

## 4-Step Loop (Aligned with senlik-vault/skills/HARNESS.md)
1. **Use:** Follow the active `SKILL.md` (or ad-hoc workflow) and note exact friction points, missing checks, or dead commands during execution.
2. **Log:** Append one compact line to `skills/usage-log.md` in `senlik-vault`:
   `YYYY-MM-DD | <agent> | <skill-name> | <task> | worked|friction|failed | <one-line lesson>`
3. **Extract (if new):** If an ad-hoc workflow is likely to run again, scaffold a new `SKILL.md` using the matching `book-to-skill` adapter (keep <150 lines, clear positive/negative triggers, provenance).
4. **Update (Kill Rule):** Propose an edit to the source `SKILL.md` ONLY when:
   - The same friction repeats 2+ times in `usage-log.md`, OR
   - A hard failure occurred (wrong output, broken command, missed safety gate).
   - Never rewrite a skill from a single anecdote.
