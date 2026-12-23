# 03: Prompts and generation
## Core idea
A precise prompt must agree with the images and express a small, causal action clearly.

## Seven-part prompt template
```text
[STYLE]
Describe the approved style in one sentence. Maintain endpoint colors and designs.
[CAMERA]
Duration: [supported seconds]. Framing: […]. Angle: […]. Movement: […] with a clear purpose. State a continuous shot if required.
[COMPOSITION AND COLOR]
Locate subjects and props using screen-relative positions. Describe the palette and lighting visible in the frames.
[CHARACTERS]
List each visible character, clothing, distinguishing features, and recurring props.
[TIMELINE]
Opening ~0.2 seconds: match the initial frame with a brief hold if appropriate.
[time range]: [subject], [cause], [one main action], [path toward screen-left/right], [expression], [hand position].
[time range]: [next subject's delayed reaction].
Final ~0.3 seconds: settle into the final frame if appropriate.
[SOUND]
Specify desired audible events and their visible causes. State dialogue/music requirements explicitly.
[CONSTRAINTS]
Maintain the established cast, object counts, identity, and scene continuity. Include relevant restrictions such as no in-scene text, subtitles, or watermark when appropriate to the brief.
```
The holds and timing are the author's defaults, not guarantees. Change them to fit the shot. Subtitles requested by the user may be added in post rather than generated inside footage.

## Failure prevention table
| Failure | Better instruction or design |
|---|---|
| Everyone reacts together | Distinct starting poses and ordered delays |
| Person performs an action intended to be wind-driven | State the cause and where the hands remain |
| Clouds/plants grow faces | Describe material, shape, texture, and movement rather than anthropomorphic shorthand |
| Wrong walking direction | Screen-relative direction plus destination |
| Ambiguous location | Identify the exact building/window/region |
| Changing object count | State exact numbers and visible starting positions |
| Object teleports | Describe its continuous path and intermediate action |
| Hat/tattoo/weather disappears | Include it in both endpoint frames |
| Prop invites unwanted behavior | Remove it from the active shot when unnecessary |
| Too many actions | Split the shot or reduce to one or two main actions |
| Timing does not match music | Leave handles; align by editing rather than rerolling blindly |

## Pre-submission review prompt
> Review only. Inspect the video prompt, both endpoint images, character/prop references, shot table, and palette. Check each prompt statement against actual positions, screen directions, colors, counts, clothing, expressions, and hand placements. Check endpoint camera geometry and background consistency, allowing planned movement. Verify physical causes, motion paths, and continuity with adjacent shots. Flag ambiguity, simultaneous actions, new objects, identity drift, and excessive complexity. List shot-specific corrections and finish with PASS or FAIL. Missing evidence is not a pass.

Use an independent reviewer when authorized and available. Review passes do not themselves grant spending authority. Quote the concrete model, duration, resolution, number of clips, and current cost before obtaining any missing approval. Check available balance without exposing credentials. Record requested and actual billed cost when available.

## Generation sequence
Use existing provider tools and current documentation. Prefer a lower-cost model for simple shots when adequate; choose higher capability for evidenced needs. Consider 720p followed by 1080p upscale when acceptable to the brief. These are budget choices, not fixed requirements.

Start with one or two difficult production shots; a successful trial remains usable footage. Review them before submitting a large batch. If balance is insufficient, stop and assemble what exists. Never recharge or buy quota as part of this workflow.

## Worked example
Instead of “the people react,” write that the father notices first, the grandmother follows one or two seconds later, and the girl reacts last. Give them different poses in the starting frame. The text and image now communicate the same order.

## Anti-patterns and takeaways
Do not regenerate identical inputs as the default fix. Inspect whether ambiguity, endpoint inconsistency, or too many actions caused the problem. Retain every take and update the offending prompt or frame before another paid attempt.

## Connects to
[Frames](ch02-shots-frames.md) establish visual evidence; [repair and finishing](ch04-editing-delivery.md) reduce unnecessary retries.
