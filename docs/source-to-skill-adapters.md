# Source adapters — build each only when first used (jiggy: not all now)

Rule: an adapter graduates from this stub to its own file/branch section after its first real run, written by the agent that ran it, with the usage-log line as proof. Until then, SKILL.md core + the row below is enough.

| Adapter | Capture | Noise to strip | Evidence downgrade | Extra bucket |
|---|---|---|---|---|
| book-to-skill (exists) | PDF/text, chapter map | Anecdote padding, dated cases | Cases chosen by author = PARTLY | Decline notes on iconic cases |
| video-to-skill (used: strategy, shopify) | Captions API -> subs -> Whisper; verify coverage | Sponsor reads, CTA, repetition | Creator results claim = UNVERIFIED | Visual-only claims flagged |
| session-transcript-to-skill | Speaker-tagged transcript | Tangents, half-decisions | Brainstorm != decision | Decision log: who decided what |
| reddit-to-skill | Thread + top comments, native read | Upvote bait, survivorship | Single thread = anecdote, max 1 | Counter-arguments in comments |
| x-post-to-skill | Grok native X read, full thread | Engagement bait, screenshots w/o source | Single post = anecdote, max 1 | Author track record check |
| reel-to-skill | IG connector transcript | Hook exaggeration | Views != revenue | On-screen text vs spoken claim |

Branch plan (book-to-skill repo): `senlik/source-to-skill` holds this spec + generated-skills manifest. Merge to main only after 3 adapter runs logged. Each generated skill stays canonical in its home repo; manifest points, never copies bodies (copies drift).
