---
name: stable-image-generation
description: Use when preparing frozen prompts or rendering separate Soft 3D Clay images across image providers, or when an image batch needs exact scene mapping or a real transparent background.
---

# Stable Image Generation

## Prompt Author

- Prompt, plan, or audit only: do not render. For vocabulary, use the `vocabulary-illustration` skill (in the GPT Image plugin) or the canonical [vocabulary workflow in the gpt-image repository](https://github.com/phatnguyen03022001/gpt-image/blob/main/AGENTS.md). Resolve the selected sense and nearest competitor; keep sense ID, anchor, and cue checks outside the image prompt. Skip `NONE`.
- Freeze a scene-to-file map and ready-to-submit text with the target surface, aspect ratio, count, order, and output background. Use one unnumbered paragraph per scene, with only visible subjects, actions, materials, and spatial layout. Put count and order in the request envelope (not in scene prose). Keep references isolated to the scene they belong to.
- Style: Soft 3D matte clay miniature, rounded forms, simple readable silhouette, soft upper-left lighting, generous margins, and two or three colors from terracotta, sage, mustard, or navy; use natural or meaning-critical colors when needed.
- Choose one mode: `white` uses a pure-white background with a subtle contact shadow; `transparent` uses an isolated subject with no backdrop, floor, checkerboard, or baked shadow. The canonical vocabulary corpus stays `white`; for explicitly requested transparent placements, produce a separately accepted derivative, not a replacement for the canonical file. Other transparent assets can start with native alpha.

## Render

- Submit the approved text unchanged; map supported settings outside the text. Use the chosen provider (ChatGPT, Meta AI, or another approved provider) and only controls actually available on that surface. Never assume provider parity, a fixed throughput, or that saying “transparent” produces alpha. If a handoff or fallback changes the frozen text, return to Prompt Author; never silently switch providers.
- For unrelated scenes, request as many separate files as the approved surface supports, e.g. “Generate exactly six separate square images, one per scene below, in order.” Six is a ChatGPT test batch size, not a guaranteed limit. Start with one scene on an unverified surface; use single-scene requests if distinct multi-output isn't supported. An API parameter for variants of one prompt is not a batch of different scenes.
- Prefer a fresh render chat for unrelated batches; reuse assigned chats only for an approved sequence, test, or same-scene correction. Keep authoring/QA chatter out. On approved ChatGPT Chrome Agent runs, follow the repository workflow: leave occupied drafts alone, assign one writer, bind each new turn, and collect originals before submitting another turn in that chat. Keep capture separate from semantic acceptance. Use the repository's `scripts/collect_images.py` only for its documented ChatGPT path, not Meta or other providers.
- Stop at provider limits or uncertain/pending submissions. Keep verified outputs in their original slots, and only retry confirmed missing or rejected scenes (at most twice per vocabulary scene unless a stricter limit applies). No collage crops or substitute images from earlier turns.

## Transparent output and acceptance

1. Where native alpha is available, explicitly enable it using the live tool schema and request PNG or lossless WebP. Otherwise keep the original and use an approved removal or mask workflow on a separable background. Preserve gaps, fine edges, pale details, and intentional semitransparency. Do not use an unapproved external service or delete colors globally; if segmentation changes decisive cues, mark the asset unverified rather than guessing.
2. Verify the downloaded original and the final transparent export, as applicable, not a thumbnail. With existing ImageMagick (no install required if already available), run `python3 scripts/check_alpha.py asset.png asset.webp` from this skill folder, listing the actual files to check. The script requires clear and visible pixels; visual inspection on light and dark backdrops is still required to catch baked backgrounds, checkerboards, damaged edges, and missing details. If the script is unavailable, inspect decoded alpha with another trusted tool. File extension or presence of a channel alone is not evidence.
3. Check one standalone file per scene, intended aspect ratio, order, distinctness, thumbnail legibility, semantic cues, and absence of unintended words or marks. Preserve original files. Report capture counts separately from passed visual checks; label missing, rejected, or unverified scenes without renumbering.
