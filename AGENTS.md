# AGENTS.md — Vocabulary Illustration

## Workflow

1. Resolve the exact sense, usage and likely competing meanings.
2. Choose DIRECT, CONTEXTUAL or NONE, then select a visual representation.
3. Design a diagnostic scene using the guide below. Describe visible content, not the educational objective. Append the art direction.
4. Generate one independent image per sense. In batches, give each image its own scene brief; start with up to six outputs and reduce on drift.
5. Inspect every returned image against the acceptance gate. Revise the concept when the meaning is wrong; regenerate only rejected or missing outputs.

## Semantic-to-visual

- DIRECT: visually distinguishable from plausible competing meanings.
- CONTEXTUAL: reinforces a sense when paired with a sentence or definition; not a standalone recognition question.
- NONE: no useful visual representation; use language instead.

Choose by meaning, not part of speech. Ask what an uninformed viewer would infer. If a different word fits equally well, redesign or use CONTEXTUAL.

| Image type | Describe | Example visual concept |
| --- | --- | --- |
| Object | Recognizable silhouette, material, characteristic parts, viewpoint | A folded terracotta umbrella with a curved handle. |
| Action | Actor, pose, object interaction, visible motion | A baker kneading dough with both palms. |
| Physical property | Diagnostic surface, shape or observable behavior | A glass vase shattered by a slight impact. |
| Comparison / degree | Matched subjects, one changing attribute, clear reference | A delivery van clearing a low arch by a hair's breadth (barely). |
| Spatial relation | Reference objects and exact relative placement | A cat sleeping between two cushions on a bench. |
| Manner / intention | Same action, contrasting gestures or circumstances | Someone carefully carrying a brimful cup without spilling. |
| Emotion / state | Facial expression, posture, relevant trigger | An exhausted commuter slumped over a suitcase. |
| Social / abstract | Participants, roles, interaction, visible consequence | Neighbors jointly lifting a fallen branch (cooperation). |
| Environment / atmosphere | Essential setting cues, density, movement | People jostling at a crowded counter beside an orderly queue (hectic). |
| Sequence / time / frequency | Consistent subject across ordered or repeated states | Several successive days showing the same plant gradually growing. |
| Cause / condition / exception | Explicit alternative states, changed condition, resulting outcome | The same gate blocks a traveler without a ticket and admits one with a ticket (unless). |
| Contrast / concession | Expected obstacle and actual contrasting outcome | An athlete crossing the finish line despite torrential rain (although). |
| Cognition / metaphor | Observable evidence, inference or a meaningful visual analogy | Footprints leading to a missing shoe (infer). |
| Emphasis / discourse | Linguistic context rather than forced pictograms | At all, merely, indeed: prefer example sentences. |

Comparisons and sequences may use multiple states within one image, but never combine unrelated vocabulary targets. Avoid decorative symbols, generic gestures and metaphors that introduce competing meanings.

## Art direction

Default prompt suffix:

> Contemporary editorial spot illustration with rounded organic geometry, lineless silhouettes and selective deep navy detail. Warm terracotta, sage green, mustard yellow and deep navy palette, natural skin tones and meaning-critical object colors. Subtle matte paper grain on colored surfaces, restrained layered shading and a soft grounding shadow. Expressive natural poses, considered composition, isolated on pure white with breathing room. Square format, no text, labels, logos, frames or watermarks.

Keep this visual language consistent across the collection. Favor distinctive silhouettes, confident shapes and purposeful negative space over generic stock clipart, sterile pictograms or photorealistic scenery. Use reference images when available and preserve their visual language. Override the default only when a different style is requested.

## Acceptance gate

- Correct intended sense and use classification; no stronger competing interpretation for DIRECT images.
- Readable at small display sizes; essential cues remain legible.
- Coherent art direction, palette, proportions, white background and composition.
- No unwanted text, answer leakage, irrelevant elements or visual defects.
- All requested independent outputs accounted for; never accept an unrelated collage.

Evaluate the rendered image, not the generator's caption.
