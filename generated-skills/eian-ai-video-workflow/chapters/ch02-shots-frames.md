# 02: Shots, style, and endpoint frames
## Core idea
Design composition, palette, and continuity before asking a video model to invent motion.

## Shot table template
| Shot | Timeline | Generate duration | Framing/angle | Camera purpose | Screen direction | Main action/expression | Moving element | Transition |
|---|---|---|---|---|---|---|---|---|
| 01 | … | … | … | … | … | … | … | … |

Allow about 0.5 seconds of spare footage where supported; round to valid provider durations. Use the original music's bars and beats when planning musical timing.

## Composition and color method
1. Inspect accessible references and identify framing, angle, subject scale, entry/exit points, and movement. Do not claim measurements from inaccessible media.
2. Alternate wide, medium, and close shots; vary angles when useful. The author's frontal-shot limit of two is a preference, not a universal rule.
3. Name what moves: subject, camera, focus, foreground, or a small gesture. If nothing serves the shot, redesign it or deliberately use stillness.
4. Explain camera movement in story terms: following a letter, revealing context, moving closer to a reaction.
5. Plan palettes per scene before drawing. The author favors eyes/head near 38% or 62% of frame width.
6. Make simple composition/color thumbnails, then grayscale them. If subject and background merge, adjust value contrast.

## Style and reference lock
Get approval of a representative style sample before making production frames. Create front/side views and key expressions for recurring characters, plus recurring props. Specify clothing, body proportions, and exact placement of tattoos or asymmetric accessories.

## Endpoint construction
Write first-frame content, final-frame content, and the intervening change before drawing. Often create the most complex endpoint first, then derive the other by editing. Reuse an existing frame for the same location and camera setup. A crop can suggest a push-in when a flat digital zoom is appropriate; it does not produce true parallax.

Follow the active image-editing tool's instructions. Inspect the whole result after a local edit because unrelated areas can drift. If a compositing tool is authorized and available, an approved patch can preserve unchanged regions; do not assume every tool supports this.

## Frame review checklist
- Every object needed by the action is present at its starting location.
- Reaction characters are visible and appropriately oriented; poses differ.
- Motion paths and destinations have space, including headroom.
- Wind direction agrees across fabric, paper, and other moving objects.
- Character identity, clothes, distinctive markings, lighting, and counts agree.
- Inspect full resolution for extra objects, stray lines, and malformed anatomy.
- Inspect at phone size for readability and subject scale.
- Overlay endpoint frames to spot unintended background, position, scale, or color drift; allow explicitly planned camera changes.
- Match dimensions and target aspect ratio; do not assume tool output is exactly 16:9.

## Reusable frame review prompt
> Compare these first/last frames with the shot plan, character references, and palette. Check all items above, locating each defect by image and region. Distinguish planned changes from accidental drift. List corrections before making edits, honoring any edit authority already given. Do not pass a frame you could not inspect.

## Worked example
The source reports a cup being about 13% larger in one endpoint. Overlaying the pair reveals the discrepancy before animation can turn it into a growing cup. Match the prop scale in the frames, then recheck the complete composition.

## Anti-patterns and takeaways
Independently redrawing endpoints encourages drift. Only mentioning a hat, rain, or marking in text may not preserve it. Establish persistent details in both images, keep reference assets consistent, and check before paying for motion.

## Connects to
[Prompt preflight](ch03-prompts-generation.md) must describe these actual frames; [editing](ch04-editing-delivery.md) handles remaining modest drift.
