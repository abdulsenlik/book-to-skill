---
name: eian-ai-video-workflow
description: "Use when planning, generating, reviewing, or finishing AI videos: storyboards, visual style, first/last frames, video prompts, continuity, generation budgets, and repair before regeneration. Actionable workflow extracted from Eian's Chinese AI video production article. Works alongside provider-specific video skills."
---
# Eian's AI Video Workflow
Author: Eian | Source: user-pasted Chinese article (descriptive English title) | Generated: 2026-11-05

## Start here
Catch errors at the cheapest stage: story text, then images, then paid animation. Use this skill as a production and quality-control overlay; use existing provider skills and tools to actually generate media.

Read the relevant chapter before performing its stage. For an existing project, resume at its current stage rather than restarting it. Honor the user's already approved story, style, tools, and budget. Ask only for missing decisions.

1. Establish duration, aspect ratio, budget, soundtrack, subtitles, concept, and references. Check the available image/video tools and editing capabilities. Create one project folder; keep versioned files.
2. Develop the story and get story approval before creating imagery. Check cause and effect, the opening hook, the single-sentence message, and whether the model can depict each shot.
3. Build a shot table and scene palette. State framing, camera position, camera movement, screen direction, main action, expression, transition, and duration. Prefer one or two main actions per shot.
4. Get style approval before production frames. Create character and recurring-prop references with exact distinctive-feature locations.
5. Describe first frame, last frame, and intervening action before drawing. Build consistent frame pairs and inspect them at full size, phone size, and as overlays.
6. Write the seven-part prompt. Review it against the actual images and references before submission. Quote current generation costs and proceed within explicit existing spending authority; otherwise obtain approval for the concrete batch. Do not assume that naming a budget delegates all decisions.
7. Generate a small set of challenging real production shots first. Inspect before expanding. For failures: trim, repair, then regenerate only the failing shot after changing its inputs.
8. Assemble, match color, align music, and export. Review the full film and archive prompts, settings, spend, versions, and lessons.

## Core judgment
- Prefer self-contained shots when the concept permits; continuous action across cuts adds continuity risk.
- Structure a comic beat or turn as problem → protagonist's solution → others' reactions. Stagger reactions and poses.
- Design around model weaknesses: crossing people, small hand-held objects, reflections, readable text, asymmetric markings, lighting changes, obscured faces, crowds, and long action chains.
- Give movement a reason: follow action, reveal context, or emphasize emotion. Alternate movement with stillness. Avoid consecutive identical framing.
- The author favors subject eyes/head near 38% or 62% of image width and few eye-level frontal shots. These are aesthetic heuristics, not compulsory rules; adapt to the brief.
- Keep important props and persistent details visible in both endpoint frames. Objects used later must already be present where physically appropriate.
- Specify screen-left/screen-right, exact counts, motion paths, causality, and hand positions. Prefer positive descriptions over a long list of prohibitions.
- Timing prompts are intentions, not frame-accurate controls. Leave editing handles and finish timing in post.
- Preserve old takes. A retry can be worse; never overwrite the only good version.
- Stop paid submissions on insufficient balance; do not purchase credits or recharge. Offer a rough cut of usable material.

## Review and authority
Use an independent, read-only reviewer when the host permits delegation. Give it the actual artifacts and criteria without the maker's favorable conclusions. Ask it to reconstruct the story before identifying problems. If independent review is unavailable, perform a separate checklist pass and disclose that limitation.

The optional four-role arrangement is producer, reviewer, requirements supervisor, and preference proxy. Use it only when enabled by the user or applicable instructions. A preference proxy may decide only within expressly delegated scope and spending authority; inferred preferences do not create permission. Existing authorization persists.

Report what was actually inspected. Extracted frames support visual checks but do not establish motion quality or audio quality. Use actual available playback/audio tools or request human review of those aspects; never claim unseen or unheard checks passed.

## Chapter index
| Chapter | Coverage |
|---|---|
| [01: Production and story](chapters/ch01-production-story.md) | Tool roles, budget, story, review orchestration |
| [02: Shots and frames](chapters/ch02-shots-frames.md) | Composition, palette, style, references, endpoint checks |
| [03: Prompts and generation](chapters/ch03-prompts-generation.md) | Seven-part prompt, preflight review, retries, failure remedies |
| [04: Editing and delivery](chapters/ch04-editing-delivery.md) | Repairs, transitions, color, sound, final review |

## Topic index
- Audio: 03, 04
- Budget and authorization: 01, 03
- Camera and composition: 02
- Character consistency: 02, 03
- Color: 02, 04
- First/last frames: 02
- Independent review and four roles: 01, 03, 04
- Prompts: 03
- Regeneration: 03, 04
- Story: 01

## Supporting files
- [Cheatsheet](cheatsheet.md): decision rules and defaults.
- [Patterns](patterns.md): reusable production techniques.
- [Glossary](glossary.md): terminology.

## Provenance and limits
Source: `/Users/senlik/senlik/assets/books/eian-ai-video-workflow.txt`. The pasted article has two main parts, eight production steps, and a closing four-role workflow; the four chapters here group these sections. Linked illustrations were not inspected; this skill derives from the supplied text, not inferred image content. The original publication title/date and article URL were not supplied.

Model IDs, prices, quotas, CLI behavior, API schemas, image-editing behavior, and provider-specific bugs in the article are unverified historical claims. Verify current provider documentation and actual output before using them. Image generation is not assumed free. The source's blanket BT.601 decode instruction is not a safe universal default: inspect actual color metadata and validate conversions. Adapt generation and editing operations to current tool capabilities. No external publishing is part of this skill.
