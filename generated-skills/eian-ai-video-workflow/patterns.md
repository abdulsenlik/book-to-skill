# Production patterns
## Cheap-stage error prevention
**When to use:** Every production stage.
**How:** Review story before imagery, images before animation, clips before batching.
**Trade-offs:** More deliberate preparation in exchange for fewer expensive retries.

## Problem → solution → reaction
**When to use:** A comic beat, reveal, or story turn.
**How:** Establish the problem, show the protagonist's response, then sequence observers' reactions.
**Trade-offs:** More readable causality; compress timing where the brief needs speed.

## Derive the simpler endpoint
**When to use:** A shot has a shared background and camera setup.
**How:** Build the richer endpoint, then edit it into the other; inspect an overlay.
**Trade-offs:** Better continuity; edits can still drift, and planned camera movement must be accounted for.

## Grayscale composition check
**When to use:** Before finalizing a palette.
**How:** Make small color thumbnails, convert to grayscale, and check subject/background separation.
**Trade-offs:** Reveals value problems; does not replace full color review.

## Seven-part video prompt
**When to use:** Submitting an endpoint-driven shot.
**How:** Specify style, camera, composition/color, characters, timeline, sound, constraints. Match every section to the actual frames.
**Trade-offs:** Clearer intent; timing and constraints are not deterministic controls.

## Independent read-only review
**When to use:** Story approval, frame checks, paid-generation preflight, and final cut review.
**How:** Supply artifacts and criteria without favorable conclusions. Require evidence and PASS/FAIL; retain findings.
**Trade-offs:** Requires authorized reviewer capability; a separate self-review is a disclosed fallback.

## Difficult production shot first
**When to use:** Evaluating a new style, model, or motion technique.
**How:** Generate one or two challenging real shots before the rest.
**Trade-offs:** Bounds exposure and keeps successes usable; one success does not guarantee the full film.

## Trim → repair → regenerate
**When to use:** A generated clip has defects.
**How:** Locate the defect, trim if possible, attempt a natural repair, then revise inputs and retry only the failing shot.
**Trade-offs:** Saves generation cost; repair effort must not compromise the result.

## Four-role oversight
**When to use:** Larger projects with explicitly enabled delegation.
**How:** Producer makes; reviewer checks; supervisor checks requirements; proxy decides within delegated preferences and budget.
**Trade-offs:** Better separation of responsibility, with coordination overhead. Proxy authority is limited to what the user actually delegated.
