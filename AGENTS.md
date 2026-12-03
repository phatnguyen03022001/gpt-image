# AGENTS.md — Vocabulary Illustration

## Workflow

1. Resolve the intended sense, usage and competing meanings.
2. Classify imageability (`DIRECT`, `CONTEXTUAL` or `NONE`); select a visual representation.
3. Describe observable content using the table below, then append the art direction.
4. Generate one independent image per request (1 call = 1 sense = 1 output); never combine multiple targets in one prompt. Run up to 6 independent requests per review batch, reducing on drift, and set square dimensions via generator parameters when supported.
5. Inspect each rendered output against the acceptance gate. Redesign ambiguous concepts and retry only rejected or missing images (max 2 retries per sense); if it still fails, downgrade `DIRECT` to `CONTEXTUAL` or `NONE`.

## Semantic-to-visual

- DIRECT: distinguishable from plausible competing meanings.
- CONTEXTUAL: reinforces meaning alongside a sentence or definition.
- NONE: use language instead of a forced illustration.

Choose by meaning, not part of speech. If viewers could infer a different meaning equally well, redesign or classify as CONTEXTUAL.

| Image type | What to describe | Example visual concept |
| --- | --- | --- |
| Object | Silhouette, material, distinctive features | Folded terracotta umbrella with curved handle. |
| Action | Actor, pose, interaction, motion | Baker kneading dough with both palms. |
| Physical property | Visible characteristic or behavior | Thin glass cracking under light pressure. |
| Comparison / degree | Matched subjects, single varying attribute | Van clearing a low arch with minimal clearance. |
| Spatial relation | Reference objects, relative positions | Cat sleeping between two cushions. |
| Manner / intention | Gestures, circumstances, contrasting actions | Two hands steadily carrying a brimful cup. |
| Emotion / state | Expression, posture, trigger | Exhausted commuter slumped over a suitcase. |
| Social / abstract | Roles, interaction, outcome | Neighbors lifting a heavy branch together. |
| Environment / atmosphere | Essential setting, density, movement | Jostling crowd beside an orderly queue. |
| Sequence / time / frequency | Repeated subject, ordered states | Same plant growing across successive stages. |
| Cause / condition / exception | Changed condition and corresponding result | Closed gate with a heavy padlock beside the same gate open with a large key. |
| Contrast / concession | Obstacle and unexpected outcome | Athlete crossing the finish line in torrential rain. |
| Cognition / metaphor | Evidence, inference or visual analogy | Wet footprints suggesting a recent visitor. |
| Emphasis / discourse | Linguistic context | At all, merely, indeed: prefer sentences. |

Use multiple states only to clarify one sense, arranged cleanly side by side in open white space without panels, borders or dividing lines. Never combine unrelated vocabulary targets. Avoid generic gestures, arbitrary symbols and misleading metaphors.

## Art direction

Default prompt suffix:

> Contemporary editorial spot illustration, rounded organic geometry, lineless silhouettes, selective deep navy details. Use 2–3 colors from a cohesive warm terracotta, sage green, mustard yellow and deep navy palette, plus meaning-critical colors when needed. Subtle matte paper grain strictly inside colored shapes, restrained layered shading, soft grounding shadows. Deliberate negative space, isolated on a flat solid pure white background with no background texture. No text, labels, logos, frames, dividing lines or watermarks.

Append *"natural skin tones, expressive natural poses"* only when people appear in the scene.

Favor confident shapes and distinctive silhouettes over stock clipart, sterile pictograms or photorealistic scenery. Maintain the collection's visual language; use consistent reference images where available. Override only for a requested alternative style.

## Acceptance gate

- Correct sense and use classification; no stronger competing interpretation for DIRECT.
- Essential cues legible at small display sizes.
- Consistent art direction, palette, proportions, composition and flat pure white background (not cream or off-white).
- No answer leakage, irrelevant details, unintended text, panel borders or visual defects.
- Every requested independent output accounted for; no unrelated collages.

Judge rendered images, not captions.
