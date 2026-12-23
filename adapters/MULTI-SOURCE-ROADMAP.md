# Multi-Source-to-Skill Adapter Roadmap

Do not build unused adapters upfront. Activate each adapter on its first real workflow run, then refine via `hooks/post-workflow-skill-hook.md`.

| Adapter | Status | Trigger to Build | Extraction Target |
|---|---|---|---|
| `book-to-skill` (core) | Active | Local PDF/EPUB/DOCX/MD or MCP book search | TOC -> chapter frameworks, principles, techniques, anti-patterns |
| `adapters/video-to-skill.md` | Active (2026-12-23) | YouTube / talk / Loom URL | Deduplicated captions -> 6-bucket skill + vault playbook |
| `adapters/session-transcript-to-skill.md` | Planned | First time an agent finishes a multi-step session worth reusing | Session log -> repeatable SOP, edge cases, exact commands, gotchas |
| `adapters/reddit-post-to-skill.md` | Planned | First Reddit post/comment thread with actionable workflow | OP + top verified comments -> filtered checklist + skepticism verdict |
| `adapters/x-post-to-skill.md` | Planned | First X thread/article with repeatable playbook | Thread + linked repo/docs -> clean workflow + live-verified links |
