# 04: Repair, finishing, and delivery
## Core idea
Use the cheapest acceptable repair before regenerating footage; then review the full sequence as a viewer.

## Repair ladder
1. Identify the exact defect, time range, and effect on the story.
2. Trim defective opening/closing frames if enough usable action remains.
3. Try a modest repair: color matching, crop/zoom, a short freeze on a clean endpoint, or localized compositing where it looks natural and tools support it.
4. If the repair damages motion or continuity, change the relevant prompt/frames and regenerate only that shot within spending authority.
5. Keep both versions and choose in the edit.

## Observed symptoms, not guaranteed provider behavior
The article reports unwanted mouth movement/music, an oversharp first frame, a final-frame snap, and dark/cool color drift. Diagnose the actual clip rather than assuming a model always has these bugs. Possible repairs include removing unwanted audio, trimming, a clean-frame hold, or matching the clip to its approved reference. A freeze is unsuitable where ongoing motion is essential.

## Finishing instructions
- Assemble by story rhythm and intended transitions. Where motivated, let an object cover the frame to carry a cut.
- The source suggests 8–16 motion-blur samples and a half-frame shutter for some coded transitions. Treat these as optional rendering settings and inspect results.
- Match brightness and saturation while preserving approved hues, accent colors, and skin tones. Avoid unsolicited grain, glow, or vignette.
- Inspect actual color matrix, range, and transfer metadata. Do not force every Seedance file to BT.601. Apply deliberate conversions and label the export correctly; compare reference frames.
- Prefer lossless intermediates where practical. For an approved 720p-to-1080p workflow, the author suggests Lanczos scaling and light sharpening. Upscaling does not recover missing detail.
- Avoid whole-film frame interpolation by default. Use targeted speed adjustments only where motion remains acceptable.
- Derive musical beat positions from the original track, then align cuts/actions in the edit.
- Audition generated sound before retaining it. Remove contaminated sound and add separate effects/music when needed and authorized.

## Final review prompt
> Inspect the finished film as a first-time viewer without the maker's conclusions. Decode the full file if tools permit; sample multiple full-resolution frames per shot and the three frames on either side of each cut. First describe the story understood and unclear parts. Then list duplicated actions, changing prop counts, continuity errors, jumps, color shifts, facial deformation, and text defects. Give timestamp, frame number where available, severity (major/minor), and suggested remedy. Separately state which motion or audio aspects were actually reviewed and which remain unverified.

Frame sampling is useful but cannot certify smooth motion, lip sync, or audio. Use playback and audio inspection if available; otherwise leave those checks to the user explicitly.

## Worked example
If the last few frames snap toward the target image, first see whether trimming removes the defect. If the ending can naturally hold, use a clean frame briefly. If the action must continue, a frozen endpoint is a poor repair; revise the endpoints or prompt and regenerate that shot.

## Delivery record
Save the final export, selected takes, original frames, approved story/style/palette, shot table, prompts, settings, review findings, costs, and short lessons. State unresolved limitations with the deliverable. Version files rather than replacing previous takes.

## Anti-patterns and takeaways
Do not hide bad movement with a repair that visibly freezes the subject. Do not claim all frames or sound were reviewed if only thumbnails were inspected. Review both technical defects and what the audience actually understands.

## Connects to
[Story audit](ch01-production-story.md) checks the audience's understanding; [generation](ch03-prompts-generation.md) determines whether a retry is worth its cost.
