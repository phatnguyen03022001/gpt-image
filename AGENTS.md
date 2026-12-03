# AGENTS.md — Vocabulary Illustration

## Workflow (Single-Turn Batch, Up to 6 Words)

1. **Resolve sense & gate imageability (`DIRECT`, `CONTEXTUAL`, `NONE`):**
   - Identify exact meaning, usage context and closest competing words.
   - Stop with `NONE` for pure grammatical, modal or discourse words (*even, merely, indeed, at all, whatsoever, arguably, frankly*)—provide a minimal-pair sentence and skip image generation.
   - For `CONTEXTUAL` senses (logic, idioms, subtle attitudes, abstract concepts), write a short anchor sentence first and illustrate that exact situation.
2. **Run Visual Reasoning before prompting:**
   - **Actor Gate (object-only by default):** If an isolated object or miniature scene without people conveys the sense clearly, omit humans and append `object-only scene, no people, no hands`. Include people only when intention, emotion, social interaction or human action is strictly required; keep to at most 2 characters when possible (tight medium shot if 3 are unavoidable) and vary age, hair and clothing across words so no mascot repeats.
   - **Blind Guessing Test:** Ask what word an uninformed viewer would guess first with the target hidden. If a broader word wins (e.g., *boy* or *plant*), redesign for sharper contrast or downgrade to `CONTEXTUAL`.
3. **Enforce Prompt Hygiene (prevent answer leakage & collage bleed):**
   - Describe **only visible physical subjects, actions, materials and spatial layout**.
   - Never put the target word, definition, part of speech, numbering (`1.`, `Case 2`, `2/6`), or trigger nouns (`vocabulary`, `flashcard`, `collection`, `series`, `set`, `batch`, `sheet`, `grid`, `collage`, `panel`) inside any image prompt—even negated.
4. **Generate independent outputs (1 word = 1 image):**
   - Submit up to 6 clean scene descriptions per ChatGPT turn, asking for the same number of separate square 1:1 images in order. A single multi-output request is preferred where supported; tool-call count is not a correctness criterion.
   - Keep orchestration (output count, ordering, new creation, aspect ratio) outside individual scene descriptions. Never ask for a combined image or attach references from another word.
   - Treat 1024x1024 as a requested size, not a guaranteed output; accept other square resolutions. Do not assume ChatGPT exposes API-only model, quality, complexity, or exact output-count controls.
   - If outputs are missing, duplicated, incorrectly ordered, or combined, preserve only individually verified matches and retry the missing/rejected words independently within the retry budget.
5. **Inspect pixels & cap retries:**
   - Check every rendered image against the Acceptance Gate (never approve from captions or accept a cropped composite).
   - Retry only rejected or missing words (max 2 retries per word). Only reference an existing image for a minor fix on that *exact same word*, and never after collage, text-leak, object-cloning or mascot-leak failures. If a sense still fails, downgrade `DIRECT` → `CONTEXTUAL` → `NONE`.

## Browser production architecture

- Reuse a pool of up to 5 explicitly assigned Chrome Agent tabs through the workspace's `BROWSER_AUTOMATION.md` and pinned Chrome DevTools CLI. One browser writer; no extra browser, daemon, or private API calls.
- Default to a **new project chat in the same tab for each batch** of up to 6 different words. Continuing a chat can work, but observed runs also produced an empty latest turn; it is not the default for unrelated batches. Reuse a conversation for an authorized correction of the same word only. Do not restart Chrome or create additional tabs merely to reset conversation context.
- Prepare the complete batch prompts and word/scene mapping before submission. Submit one turn per assigned tab concurrently, then wait for the new turn and its rendered outputs. Bind the exact chat URL and newly observed turn key; never count thumbnails from previous turns.
- Keep the existing tabs until their outputs are captured and reviewed. Use bounded readiness checks; an idle composer alone does not establish successful generation. Preserve partial results and report missing outputs; do not automatically resubmit a timed-out or ambiguous turn.
- Capture original rendered PNG blobs locally before starting the next batch. The capture report records actual counts, dimensions, byte lengths and SHA-256 hashes. Transport completeness is not semantic acceptance. Verify visual content, square framing, ordering and distinctness before assigning a file to a word. Do not crop rectangular outputs to make them appear accepted.
- Use only exposed UI controls. Defaults are 5 concurrent tabs and 6 requested outputs per tab, based on observed behavior rather than a guaranteed platform limit. Stop on platform limits or browser identity changes; do not retry around them.

### Local capture helper

Run from the repository on the authorized Mac (direct shell or SentinelX). No third-party Python dependencies. The script is read-only toward the browser and does not submit prompts, navigate, close tabs, or start the daemon.

~~~sh
python3 scripts/collect_images.py inspect --project "$PROJECT_URL" --pages 23 25 26 28 29
python3 scripts/collect_images.py collect --manifest "$MANIFEST" --output "$NEW_OUTPUT_DIR"
~~~

Use session-local page IDs discovered for the assigned tabs; the IDs above are examples. Inspect before submission to establish prior turn keys, then inspect after submission to bind only the new turn. Create the manifest with the exact project URL and a `jobs` array; each job contains `page_id`, `url` (stable chat URL), `turn_key` (newest turn key), and `expected_count` (1-6). Keep the intended word/scene order separately for pixel QA. The output directory must not already exist; files are named by page and output ordinal, with a `capture.json` report. Exit 0 = complete capture, 2 = partial capture, 1 = preflight or input failure. No automatic retry or overwrite. An incomplete report may contain usable files; do not silently approve them.

Verify with `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`.

## Semantic-to-visual playbook

Choose by visual representability, not part of speech or CEFR level.

| Meaning group | Use | People? | How to design the scene | Example concept |
| --- | --- | --- | --- | --- |
| Concrete object | DIRECT | No | Recognizable silhouette, material, distinctive parts | Folded terracotta umbrella with curved wooden handle. |
| Spatial relation | DIRECT | No | Minimal reference objects with unambiguous placement | Small clay cat curled between two identical cushions. |
| Physical property | DIRECT | No | Observable surface or behavior; use 2 contrasting palette colors for tangled or overlapping forms | Two cords—deep navy and terracotta—twisted tightly into an interlocking mass (*tangled*). |
| Action | DIRECT | Only if needed | Clear actor/tool interaction and unmistakable motion | Tilted ceramic pitcher pouring a clean stream into a glass. |
| Degree / comparison (*barely, slightly, extremely*) | DIRECT / CONTEXTUAL | No | Extreme physical clearance or matched objects varying on one trait | Miniature delivery van passing under a low stone arch with a sliver of clearance (*barely*). |
| Frequency / time (*rarely, occasionally, eventually*) | CONTEXTUAL | No | 4–5 identical objects left-to-right; place outliers **off-center** (never dead center, which reads as *unique*) | Five identical terracotta pots in a row: four plain leafy plants, only the fourth blooming red (*rarely*). |
| Logic / cause / exception (*unless, although, consequently*) | CONTEXTUAL | Prefer no | Anchor to a short sentence; arrange cause and effect along a **diagonal depth line** to fill the square | Soccer ball shattering a windowpane in the upper left, glass shards landing in a flowerpot in the lower right (*consequently*). |
| Intention & manner (*accidentally, deliberately, reluctantly*) | DIRECT / CONTEXTUAL | Yes | Lock meaning with **gaze direction + body posture**, not just the action | Looking away while an elbow knocks over a mug (*accidentally*) vs. staring at the mug while one finger pushes it off (*deliberately*). |
| Attitude & near-synonym nuance (*arrogant, ironic, sarcastic*) | CONTEXTUAL | Varies | Show situational irony or bystander reactions, never an isolated pose | Miniature fire truck with its own engine hood smoking (*ironic*); figure flaunting a trophy while two bystanders grimace (*arrogant*). |
| Cognition, social & abstract (*infer, integrity, nostalgic*) | CONTEXTUAL | Varies | Combine **trigger + observable evidence + consequence** on a diagonal layout so details stay large | Tipped blue paint can in the lower left with wet pawprints leading diagonally to a sage sofa in the upper right (*infer*). |
| Idioms (*break the ice, under the weather, cost an arm and a leg*) | CONTEXTUAL | Yes | **Never illustrate literally**; depict the figurative real-life situation with an anchor sentence | Buyer staring wide-eyed at a tiny watch beside a towering pile of cash while holding an empty wallet (*cost an arm and a leg*). |
| Discourse / modal / emphasis (*even, merely, indeed, whatsoever, arguably*) | NONE | No | Do not generate an image; teach with contrasting minimal-pair sentences | *arguably*: "This is the best solution." vs. "This is arguably the best solution." |

Use multiple states only when essential to clarify one sense, spaced cleanly in open white space without frames or dividers. Never combine unrelated vocabulary targets.

## Art direction

Keep prompts **affirmative and concise**—enforce bans at the Acceptance Gate rather than listing forbidden layout nouns inside prompts. Apply palette colors to clothing, props and furnishings; keep animals, skin tones and food in natural colors.

**Default style — Soft 3D Clay Miniature:**

> Single isolated soft 3D matte clay miniature vignette, centered in generous pure white space, smooth rounded stylized forms, clean studio softbox lighting, soft subtle grounding shadow. Use 2–3 colors from a warm terracotta, sage green, mustard yellow and deep navy palette, plus natural or meaning-critical colors when needed. Flat pure white background, clean blank margins, completely wordless.

**Alternative style — Editorial 2D** (only when flat 2D is explicitly requested):

> Single isolated contemporary editorial book illustration, centered in generous pure white space, rounded organic geometry, lineless silhouettes, selective deep navy details, subtle matte paper grain inside colored shapes only, restrained layered shading, soft grounding shadow. Use 2–3 colors from a warm terracotta, sage green, mustard yellow and deep navy palette, plus natural or meaning-critical colors when needed. Flat pure white background, clean blank margins, completely wordless.

**Actor Gate modifier (mandatory):**
- **No people needed (default):** append `object-only scene, no people, no hands`.
- **People essential:** append `expressive natural pose, distinct character appearance` and specify fresh clothing, age and hair.

## Acceptance gate

Inspect rendered pixels—never approve from captions. Reject any output that fails:

- **Execution count:** Exactly 1 independently verified standalone `1:1` image per word—reject any composite, grid, multi-panel layout, dividing lines or rectangular crop.
- **Sense accuracy:** Matches target sense and classification; passes the Blind Guessing Test for `DIRECT`; idioms depict figurative meaning, never literal puns.
- **Zero leakage / cloning:** No unrequested people or hands, no repeated mascot, and no objects cloned from prior words.
- **Legibility & framing:** Essential cues large and readable at thumbnail size; clean margins (subject never clipped at edges); off-center placement for frequency.
- **Visual purity:** Consistent style, natural coloring on animals/skin/food, flat pure white background (not cream or off-white). Completely wordless—reject any text, answer leakage, logos, watermarks, UI icons (checkmarks, X marks, arrows) or comic VFX (breath puffs, exclamation marks/sparks, sweat drops, motion lines, thought bubbles).
