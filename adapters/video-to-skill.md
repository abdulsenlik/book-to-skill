---
name: video-to-skill
parent: book-to-skill
status: active
updated: 2026-12-23
---

# Adapter: Video-to-Skill (YouTube / Talks / Loom)

Extends `book-to-skill` to convert spoken video lessons into structured, agent-retrieval-optimized skills without bloating token context.

## Step 1: Low-Token Ingestion (Stop at First Success)
1. **Captions first:** `yt-dlp --no-simulate --skip-download --write-auto-sub --write-sub --sub-lang "en,en-orig" --sub-format "vtt/srt/best" -o "/tmp/v2s/%(id)s.%(ext)s" "<url>"`.
   - Clean VTT/SRT by stripping timestamps, HTML tags, and rolling duplicate lines before reading into LLM context (typically 65-80% token reduction).
2. **Stop on HTTP 429:** Never hammer YouTube timedtext on 429. Fall back to native YouTube MCP connector (if credits > 0), metadata/chapters via `--dump-single-json`, or local Mac OpenCLI / Whisper.
3. **Audio fallback (only when captions absent, not 429):** `yt-dlp -x --audio-format mp3 --audio-quality 9` + local `faster-whisper` (`tiny` or `base` model).
4. **Honesty rule:** If only metadata/chapters were retrieved, tag the output `PARTIAL` and never invent spoken claims.

## Step 2: Structure Extraction (6 Buckets)
Extract into structured markdown (no anecdote padding):
1. Formulas / equations / hard numbers
2. Core concepts & definitions
3. Named frameworks & ASCII decision trees
4. Step-by-step workflows with done-checks
5. Criteria, filters, hard gates, and anti-patterns
6. Diagnostic questions

## Step 3: Grok-Bot-Retrieval Optimization
- Keep `SKILL.md` under 150 lines; put detailed scorecards and worksheets in sibling files (`CRITERIA.md`, `WORKSHEET.md`).
- Write YAML frontmatter `description` with both positive triggers ("Use when...") and negative triggers ("Do NOT use when...").
- Include attribution to the original creator + exact video URL + extraction date.
- Attach the post-workflow self-improvement hook (`hooks/post-workflow-skill-hook.md`).
