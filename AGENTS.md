# AGENTS.md — Vocabulary Image Generation

## Objective

Produce clear, consistent educational illustrations that support the intended vocabulary sense. Semantic accuracy takes precedence over visual appeal and output volume.

## Workflow

1. Resolve the target sense, part of speech, usage context and likely confusions. Do not generate from an ambiguous word alone.
2. Decide whether an image can convey that sense directly, only with context, or not usefully at all.
3. Design the visual concept before invoking the image generator. Specify observable subjects, actions, relationships and contrasts. Remove irrelevant elements.
4. Combine the concept with the shared visual standard. Keep the instruction concise and specific to the requested output.
5. Generate independent images, preserving the mapping from requested sense to returned image. Never assume output order or count is correct.
6. Inspect every actual image for semantic accuracy, visual compliance and completeness. Retry only rejected or missing images.

## Visual standard

Default: minimal flat 2D illustration, pure white background (#FFFFFF), restrained muted colors, square canvas (1:1), centered composition and generous padding. Use clear silhouettes and natural proportions. Aim for the main composition to occupy approximately 75–80% of the canvas along its longest dimension, adjusting for semantic clarity.

No text, letters, captions, answer labels, logos, watermarks, borders, decorative cards or unrelated scenery. Use only essential props and symbols. A comparison or sequence within one image is allowed when needed to express a single sense; a collage of unrelated vocabulary targets is not.

Do not silently switch between flat illustration, soft 3D and photorealism. Follow any explicitly requested style instead of the default.

## Semantic-to-visual reasoning

Choose the representation by meaning, not solely by part of speech.

| Meaning | Preferred representation |
| --- | --- |
| Concrete object | Isolated recognizable object |
| Observable action | Actor and unmistakable action |
| Physical property or degree | Controlled comparison with a clear reference |
| Spatial relation | Minimal objects with unambiguous positioning |
| Manner | Contrast the same action performed differently |
| Frequency or temporal relation | Repeated instances or ordered states |
| Abstract concept or emotion | Minimal situation with diagnostic visual cues |
| Conditional exception | Contrast default restriction with the specific exception |
| Concession | Show an expected obstacle and an outcome despite it |
| Emphasis, stance or discourse marker | Use linguistic context; avoid forced standalone images |

Classify intended use:
- DIRECT: sufficiently discriminative for recognition among plausible alternatives.
- CONTEXTUAL: useful alongside an example sentence or definition, not sufficient for standalone recognition.
- NONE: no useful visual representation identified; do not fabricate one.

These are operational categories, not claims that every word in a category is equally imageable.

Before generation, ask: What would a viewer infer without knowing the target? Would a nearby meaning fit equally well? If so, change the concept or restrict its use to contextual learning. Do not mistake a depicted example for a unique definition.

## Prompt construction

Use a short visual description followed by a stable style suffix. Describe what should actually appear, not lengthy abstract instructions about teaching or the target word. Keep each target and its visual concept independent.

Default suffix:

> Minimal flat 2D illustration, pure white background, muted colors, centered composition, generous padding, square format, no text, no border.

Examples of visual concepts (append the suffix):

- Between: A blue ball positioned midway between two identical yellow cubes.
- Pour: A tilted pitcher with a continuous stream of water flowing into a glass.
- Fragile: Two identical thin glass ornaments, one intact and one shattered after a small impact.
- Hectic: A crowd jostling in conflicting directions beside an orderly queue. Emphasize the chaotic side; contextual if the contrast remains ambiguous.
- Barely (by a narrow margin): A truck passing under a bridge with a tiny visible clearance.
- Unless: Two states of the same gate, closed without a required key and open with it. Contextual; pair with a sentence such as "You cannot enter unless you have the key."
- Although: An athlete successfully crossing a finish line in heavy rain. Contextual; pair with "Although it was raining, she finished the race."
- At all (negative emphasis): Do not substitute a generic stop gesture or empty room for the grammatical meaning. Prefer sentence context.

Examples are design hypotheses, not pre-approved assets. Preserve the requested sense when adapting them.

## Batch generation

- Request one independent image per sense, never a sheet containing multiple vocabulary targets.
- Use a provisional batch size of 6 for experiments; reduce to 1–4 when instructions are complex or outputs drift.
- When requesting multiple outputs, provide distinct visual concepts and a consistent style. Verify the generator actually returns separate images.
- Batch sizes of 4 and 6 have produced separate outputs in informal trials, but failures also occurred with small batches. A 10-target trial returned a collage and a subsequent attempt returned only six images. These observations do not establish a technical maximum or a reliable success rate.
- Do not claim that prompts are delivered verbatim, that separate requests isolate context, or that a specific batch size is guaranteed unless the interface provides evidence.
- If a batch fails, simplify the brief, reduce the batch, or use individual requests. Stop repetitive retries when the same failure persists and report the limitation.

## Acceptance gate

Reject or restrict an asset if any applicable check fails:

- Correct target sense and intended context.
- Clear distinction from plausible competing meanings for DIRECT use.
- Readable at the intended display size.
- One independent output per requested target.
- Consistent style, white background, aspect ratio and appropriate margins.
- No unintended text, answer leakage, logos, watermarks or visual artifacts.
- No unnecessary detail, confusing composition or duplicate content.
- Output provenance and publication rights suitable for the intended use.

Inspect rendered pixels; a successful generation call or a descriptive caption is not evidence of semantic correctness. Treat size and color targets as requirements to verify, not guaranteed prompt effects.

## Benchmarking

Compare batch sizes (e.g. 1, 2, 4, 6, 8, 10) on the same representative set of easy and difficult senses, with the same style and repeated trials. Record requested and returned counts, sense-to-image mapping, generation settings available to the operator, failures, retries and accepted assets. Use independent semantic review where feasible.

Report:
- Completeness = correctly mapped independent outputs / requested outputs.
- Semantic acceptance = outputs accepted for their intended use / evaluated outputs.
- Style compliance = outputs meeting the visual standard / evaluated outputs.
- First-pass yield = accepted outputs without retry / requested outputs.
- Accepted assets per request and, when measurable, per unit time and cost.

Do not report a success rate from anecdotal trials. Select the batch size that maximizes accepted assets while meeting the required quality, not the raw number generated.

## Scope and safety

Follow the user's current instructions. Do not publish confidential source material, credentials or personal information. Do not introduce infrastructure, API integrations, runtime generation, dependencies or automatic publishing unless explicitly required. Report uncertainty and actual blockers rather than inventing capabilities or claiming success from a tool invocation alone.
