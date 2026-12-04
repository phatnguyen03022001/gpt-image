# AGENTS.md — Vocabulary Illustration

## Workflow (Single-Turn Batch, Up to 6 Words)

The unit of illustration is one selected sense in a specific context; each word in the batch and execution rules denotes one selected sense. Illustrate observable evidence of that sense, not its spelling or abstract label.

1. **Resolve the sense and contrast.** Use the supplied canonical sense ID when available; do not invent a parallel ID system. Before rendering, record the following in a compact working mapping (no separate schema or manual approval required unless requested):
   - `sense_id` (if supplied), `sense`, and intended usage context.
   - `confusable_with`: the closest plausible competing meanings, not merely unrelated words.
   - `decisive_visual_cues`: visible evidence that distinguishes the intended sense from those competitors.
   - `anchor_sentence` for contextual use, `imageability`, `requires_people` for the chosen scene, and the final physical scene description.
   - **Cross-sense Consistency:** When relevant sibling senses or semantic clusters are available, include the plausible competitors in the existing contrast and preserve distinguishing cues and relative contrasts across scenes and batches (e.g. comparable contexts for annoyed, angry and furious). Do not invent new sense IDs or require exhaustive lookups for unrelated senses.
2. **Design the smallest discriminating scene.**
   - Translate the decisive cues into physical objects, actions, states, materials and spatial relations. Use a natural, short anchor that matches the exact scene; do not change the meaning to fit a convenient picture.
   - Prefer one coherent moment. For a property or degree, compare matched objects under the same relevant condition, changing only the distinguishing property. For intention or attitude, use gaze, posture, action and its effect on others. For abstract concepts, show a concrete situation with evidence of the relevant choice, cause or consequence.
   - **Counterfactual Contrast:** Mentally remove or minimally change the decisive cue or cue combination while keeping unrelated scene details fixed. Check whether the intended interpretation weakens or shifts toward the closest competing meaning. If not, redesign the cues. This is a reasoning check, not a request for additional images.
   - **Semantic Salience:** Make decisive visual cues the primary visual focus, not merely visible. Reduce competing objects, actions or decorative details that could dominate interpretation. For actions, foreground the physical interaction or result; for properties and relations, foreground the distinguishing attribute or relation rather than its carrier.
   - Remove decorative props, patterns, actors and other details that neither establish the situation nor distinguish the sense. Keep each essential cue large at thumbnail size. Never represent time frequency with a spatial ratio or imply an unobservable causal history from an endpoint alone.
   - **Actor Gate (object-only by default):** If an isolated object or miniature scene without people conveys the sense clearly, omit humans and append `object-only scene, no people, no hands`. Include people only when intention, emotion, social interaction or human action is strictly required; keep to at most 2 characters when possible (tight medium shot if 3 are unavoidable) and vary age, hair and clothing across words so no mascot repeats.
   - **Visual Feasibility:** Check that all required visual cues can coexist in one physically coherent static scene and remain simultaneously visible, unobstructed and distinguishable at thumbnail size. Specify viewpoint only when needed to preserve those cues. For CONTEXTUAL, the anchor may establish facts that are not directly visible; the image must still supply its own decisive visual evidence. Simplify or redesign infeasible scenes before freezing the prompt.
3. **Gate imageability by educational value.**
   - `DIRECT`: an unprimed viewer can identify the intended meaning from the image alone and distinguish the nearest competitor; exact English wording is not required.
   - `CONTEXTUAL`: the image and its anchor together convey the intended meaning; the image adds a meaningful visual cue or clarification compared with the anchor alone. Do not require blind guessing from an image without its anchor.
   - `NONE`: no defensible scene adds meaningful value, or a competing reading remains misleading. Skip rendering; use text or a contrasting example instead. Default to NONE for purely grammatical, modal or discourse functions and time/logic relations without observable distinguishing evidence.
   - Before rendering, challenge the scene against the closest competing interpretation. For CONTEXTUAL, mask the target in the anchor and compare what can be inferred with and without the proposed visual cues. If the image adds nothing, simplify or skip it. Reclassify only on semantic evidence, not on tool failure.
4. **Enforce Prompt Hygiene (prevent answer leakage & collage bleed):**
   - Describe **only visible physical subjects, actions, materials and spatial layout**.
   - Never put abstract target labels, definitions, part of speech, numbering (`1.`, `Case 2`, `2/6`), or trigger nouns (`vocabulary`, `flashcard`, `collection`, `series`, `set`, `batch`, `sheet`, `grid`, `collage`, `panel`) inside any image prompt—even negated. Concrete object/action/property names are allowed when they describe visible evidence, even if they coincide with the target word.
   - Freeze the physical scene description before rendering; keep the semantic mapping, anchor, and cue reasoning outside the image prompt.
5. **Generate independent outputs (1 word = 1 image):**
   - Submit up to 6 clean scene descriptions per ChatGPT turn, asking for the same number of separate square 1:1 images in order. A single multi-output request is preferred where supported; tool-call count is not a correctness criterion.
   - Keep orchestration (output count, ordering, new creation, aspect ratio) outside individual scene descriptions. Never ask for a combined image or attach references from another word.
   - Treat 1024x1024 as a requested size, not a guaranteed output; accept other square resolutions. Do not assume ChatGPT exposes API-only model, quality, complexity, or exact output-count controls.
   - If outputs are missing, duplicated, incorrectly ordered, or combined, preserve only individually verified matches and retry the missing/rejected words independently within the retry budget.
6. **Inspect pixels & cap retries:**
   - Check every rendered image against the Acceptance Gate (never approve from captions or accept a cropped composite).
   - Retry only rejected or missing words (max 2 retries per word). Only reference an existing image for a minor fix on that *exact same word*, and never after collage, text-leak, object-cloning or mascot-leak failures. For a semantic failure, redesign the decisive cues or reconsider imageability. For a render failure, retain the semantic classification and mark `RENDER_FAILED`. Reclassify only on semantic evidence, never because rendering failed.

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

Choose by visual representability, not part of speech or CEFR level. These are candidate scene patterns, not automatic classifications or guarantees of success.

| Meaning group | Discriminating cue / scene pattern |
| --- | --- |
| Concrete object, spatial relation, action | Recognizable silhouette or unambiguous physical relation/action. E.g. folded umbrella with curved handle; cat between identical cushions; tilted pitcher pouring water into a glass. |
| Physical property | Show the property while intact or demonstrate its response under a relevant condition. For fragile, gently support a thin intact glass goblet beside a thick steel one; for brittle, contrast a dry twig snapping under bending with a fresh twig bending without breaking. Avoid substituting damage for susceptibility to damage. For tangled or overlapping forms, use two contrasting palette colors to make the intertwined cords distinguishable. |
| Degree and quantity | Hold other attributes constant. For slightly, use two plain cylindrical cups of equal diameter with a small height difference and aligned bases. For barely, a truck succeeding in passing under a bridge with minimal positive clearance. For scarce, two shoppers with empty baskets reaching toward one remaining loaf on an otherwise empty shelf, not merely a rare object. |
| Intention and manner | Contrast the actor's gaze, goal and physical action. For accidentally, a sleeve knocks over a domino while the person reaches for a mug; for deliberately, a person looking at and pushing a domino with a finger. For reluctant, visibly uneasy posture while accepting an item, not refusing or fearing it. |
| Social attitude and cognition | Show decisive interaction or evidence, not an isolated expression. For arrogant, dismiss another person's offering while looking down on them; for infer, a person examines muddy pawprints leading to a dog with muddy paws; for skeptical, a doubtful reaction to a questionable claim and its evidence. |
| Abstract choice and memory | Establish a concrete choice, opportunity or emotional link. For integrity, voluntary payment at an unattended fruit stand, with an anchor establishing nobody was watching; for nostalgic, an older person holds a childhood object and a photograph of that same object. |
| Idioms and situational irony | Depict the figurative real-world situation with an anchor, never a literal pun. For spill the beans, one person whispers the location of a hidden surprise gift and the listener reacts; for cost an arm and a leg, payment of a disproportionately large sum for a small item. For break the ice or backfire, the anchor must establish prior tension or original intention and the scene must add evidence of the changed outcome; skip if it cannot. For ironic, use an unexpected outcome whose contrast is established by the anchor. |
| Time, frequency, logic, discourse | Default to NONE when a static scene cannot add evidence of the actual relation. E.g. rarely/occasionally are not spatial proportions; eventually is not simply a final state; although/consequently/unless are not just adjacent events; arguably/frankly are not standalone physical situations. Use contrasting sentences instead. |

Use multiple physical objects or states only when essential to clarify one sense, arranged in one coherent unframed scene. Do not combine unrelated targets or fabricate chronology with disconnected scenes.

## Art direction

Keep prompts **affirmative and concise**—enforce bans at the Acceptance Gate rather than listing forbidden layout nouns inside prompts. Apply palette colors to clothing, props and furnishings; keep animals, skin tones and food in natural colors.

**Only style — Soft 3D Clay Miniature:**

> Single isolated soft 3D matte clay miniature vignette, centered in generous pure white space, smooth rounded stylized forms, clean studio softbox lighting, soft subtle grounding shadow. Use 2–3 colors from a warm terracotta, sage green, mustard yellow and deep navy palette, plus natural or meaning-critical colors when needed. Flat pure white background, clean blank margins, completely wordless.

**Actor Gate modifier (mandatory):**
- **No people needed (default):** append `object-only scene, no people, no hands`.
- **People essential:** append `expressive natural pose, distinct character appearance` and specify fresh clothing, age and hair.

## Acceptance gate

Inspect rendered pixels—never approve from captions. Reject any output that fails:

- **Execution count:** Exactly 1 independently verified standalone `1:1` image per word—reject any composite, grid, multi-panel layout, dividing lines or rectangular crop.
- **Sense accuracy (Semantic QA):**
  - Match the selected sense, exact approved scene, required cues and anchor. Verify that neither a missing action nor an added element changes the intended reading.
  - For DIRECT, test with the target hidden and without the anchor; identify the meaning and rule out the closest competitor. For CONTEXTUAL, use the masked anchor plus image and compare with the masked anchor alone; require useful visual evidence, not merely a decoration for a sentence that already explains the meaning. Judge whether the illustration adds clarification; answer accuracy alone does not measure learning or retention.
  - For idioms, verify the figurative reading. For subtle relations, do not assume that a static endpoint establishes intent, chronology or causality absent the anchor.
  - An evaluator with access to the answer cannot claim a blind test. When validating an ambiguous case or benchmarking a method, use an independent evaluator without the target or semantic mapping; report the available evidence and uncertainty. Do not claim human learning effectiveness from AI evaluations.
- **Zero leakage / cloning:** No unrequested people or hands, no repeated mascot, and no objects cloned from prior words.
- **Legibility & framing:** Essential cues large and readable at thumbnail size; clean margins (subject never clipped at edges).
- **Visual purity:** Consistent style, natural coloring on animals/skin/food, flat pure white background (not cream or off-white). Completely wordless—reject any text, answer leakage, logos, watermarks, UI icons (checkmarks, X marks, arrows) or comic VFX (breath puffs, exclamation marks/sparks, sweat drops, motion lines, thought bubbles).
