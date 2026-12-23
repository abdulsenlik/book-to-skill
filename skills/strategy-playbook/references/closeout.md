# Workflow closeout

After every extraction, application, or test performed with this skill, carry out this checklist in the same session.

1. Record full/partial source coverage and evidence locations in the playbook.
2. Update the vault index and experiment ledger. Keep proposed tests pending until observed results exist.
3. Append one entry to `references/experience.md` with source IDs, what worked, failure or uncertainty, rule changed or reason for no change, and verification performed. Keep public repo experience generic and free of client data.
4. Update the source adapter only for a source type used in this run. Reuse book-to-skill for books and video-lens for YouTube. Add Reddit/X adapters when those workflows are actually exercised.
5. Run the generated-skill scanner on changed skills and perform the relevant retrieval checks.
6. Refresh the repository's generated book snapshots with `python3 tools/sync_generated_skills.py` from the book-to-skill checkout. Inspect the diff and preserve concurrent edits if the script reports a conflict.
7. Refresh the portable strategy skill and generic source-card mirrors in the founder-playbook fork when they change. Keep the book-to-skill copy as the workflow source and the vault as the source of playbook knowledge. Check both repository diffs.
8. Commit and push the current user-owned branch when authorized for that repository. Report branch and commit. Keep raw sources and private project applications in the local vault.

The UserPromptSubmit hook points triggered sessions here. It is a reminder for the executing agent to perform closeout. It does not assess outcomes, rewrite prompts, or publish by itself. Hook execution depends on host trust and session reload. When no injected context appears, follow this checklist directly.
