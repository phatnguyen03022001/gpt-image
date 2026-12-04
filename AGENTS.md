# AGENTS.md — Vocabulary Illustration

## Workflow — Semantic Design, Render-only, QA

The unit of work is one selected sense in a specific context, not a word. Illustrate observable evidence of that sense, not its spelling or abstract label.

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
   - **Actor Gate:** Use objects only if sufficient; omit people and hands unless essential to the cue. Prefer at most two people; use more only if indispensable. Vary age, hairstyle, clothing and appearance across senses.
   - **Visual Feasibility:** Check that all required visual cues can coexist in one physically coherent static scene and remain simultaneously visible, unobstructed and distinguishable at thumbnail size. Specify viewpoint only when needed to preserve those cues. For CONTEXTUAL, the anchor may establish facts that are not directly visible; the image must still supply its own decisive visual evidence. Simplify or redesign infeasible scenes before freezing the prompt.
3. **Gate imageability by educational value.**
   - `DIRECT`: an unprimed viewer can identify the intended meaning from the image alone and distinguish the nearest competitor; exact English wording is not required.
   - `CONTEXTUAL`: the image and its anchor together convey the intended meaning; the image adds a meaningful visual cue or clarification compared with the anchor alone. Do not require blind guessing from an image without its anchor.
   - `NONE`: no defensible scene adds meaningful value, or a competing reading remains misleading. Skip rendering; use text or a contrasting example instead. Default to NONE for purely grammatical, modal or discourse functions and time/logic relations without observable distinguishing evidence.
   - Before rendering, challenge the scene against the closest competing interpretation. For CONTEXTUAL, mask the target in the anchor and compare what can be inferred with and without the proposed visual cues. If the image adds nothing, simplify or skip it. Reclassify only on semantic evidence, not on tool failure.
4. **Freeze clean scene prompts before generation.** Keep the semantic mapping outside the render request. The render-only worker receives the approved physical descriptions, shared art direction and output instructions, not the target list, definitions, anchors, reasoning or QA tasks. Prefer an independent render-only context for pooled production. Existing chats can generate new images; a new conversation is not a prerequisite for a new image. For direct execution, explicitly request new standalone images from the frozen physical descriptions. Do not assume a clean tool prompt isolates earlier conversation context. Prefer a fresh render-only chat when conflicting context is likely to interfere, and require it after confirmed context leakage. Do not let the worker redesign scenes or choose which senses to render.
   - Describe only visible subjects, actions, materials, counts, poses, expressions and spatial layout. Concrete object/action/property names are allowed, even if they coincide with a target word (e.g. umbrella). Do not include abstract target labels, definitions, parts of speech, answer text, item numbering or layout trigger nouns (vocabulary, flashcard, collection, series, set, batch, sheet, grid, collage, panel) in individual scene descriptions.
   - Request one independent square 1:1 image per selected DIRECT or CONTEXTUAL sense. Up to six descriptions per render-only request have worked experimentally, not as a guaranteed capability. Prefer smaller requests for difficult compositions. Keep count, ordering, fresh creation and aspect ratio outside the scene descriptions. Never use references from another sense or request combined output.
   - Treat 1024x1024 as a requested size, not a guarantee; accept other square resolutions. Do not assume API-only controls are available. A returned count is not proof of correct scene binding.
5. **Review pixels independently of rendering.** Bind each actual image to its intended scene before assigning it to a sense. Apply both acceptance gates below. Preserve verified matches only; mark unknown, missing or failed outputs explicitly.
   - For a semantic failure, redesign the discriminating cue or reconsider imageability before another attempt. For a render failure (including scene mismatch, missing image, wrong aspect ratio, unwanted effects or clipping), retain the semantic classification and mark `RENDER_FAILED` until corrected. A failed render does not prove NONE.
   - Retry only rejected or missing senses, at most two retries per sense, after confirming the prior attempt's outcome. After a confirmed multi-output failure, retry one scene per fresh render-only chat. After composite, text leakage, cloning or scene-binding failures, regenerate without references in a fresh render-only chat; if an authorized independent surface is unavailable, return clean prompts and report the limitation. Reference an existing image only for an authorized minor correction of that exact sense. Stop on platform limits or ambiguous outcomes; do not silently approve or automatically resubmit them.

## Browser production architecture

- Reuse a pool of up to 5 explicitly assigned Chrome Agent tabs through the workspace's `BROWSER_AUTOMATION.md` and pinned Chrome DevTools CLI. One browser writer; no extra browser, daemon, or private API calls.
- Reuse existing render-only project chats in assigned tabs for new batches of up to 6 selected senses when the prior turn is complete and its outputs have been captured and reviewed. Request fresh standalone images without cross-sense references and bind the new turn. Start a new render-only chat when needed for context isolation or under the retry rules above. Do not restart Chrome or create additional tabs merely to reset conversation context.
- Prepare the complete render-only batch prompts and separate sense/scene mapping before submission. Do not include the mapping in the render chat. Submit one turn per assigned tab concurrently, then wait for the new turn and its rendered outputs. Bind the exact chat URL and newly observed turn key; never count thumbnails from previous turns.
- Keep the existing tabs until their outputs are captured and reviewed. Use bounded readiness checks; an idle composer alone does not establish successful generation. Preserve partial results and report missing outputs; do not automatically resubmit a timed-out or ambiguous turn.
- Capture original rendered PNG blobs locally before starting the next batch. The capture report records actual counts, dimensions, byte lengths and SHA-256 hashes. Transport completeness is not semantic acceptance. Verify visual content, square framing, ordering and distinctness before assigning a file to a sense. Do not crop rectangular outputs to make them appear accepted.
- Use only exposed UI controls. Defaults are 5 concurrent tabs and up to 6 requested outputs per tab, based on observed behavior rather than a guaranteed platform limit. Stop on platform limits or browser identity changes; do not retry around them.

### Local capture helper

Run from the repository on the authorized Mac (direct shell or SentinelX). No third-party Python dependencies. The script is read-only toward the browser and does not submit prompts, navigate, close tabs, or start the daemon.

~~~sh
python3 scripts/collect_images.py inspect --project "$PROJECT_URL" --pages 23 25 26 28 29
python3 scripts/collect_images.py collect --manifest "$MANIFEST" --output "$NEW_OUTPUT_DIR"
~~~

Use session-local page IDs discovered for the assigned tabs; the IDs above are examples. Inspect before submission to establish prior turn keys, then inspect after submission to bind only the new turn. Create the manifest with the exact project URL and a `jobs` array; each job contains `page_id`, `url` (stable chat URL), `turn_key` (newest turn key), and `expected_count` (1-6). Keep the intended sense/scene order separately for pixel QA. The output directory must not already exist; files are named by page and output ordinal, with a `capture.json` report. Exit 0 = complete capture, 2 = partial capture, 1 = preflight or input failure. No automatic retry or overwrite. An incomplete report may contain usable files; do not silently approve them.

Verify with `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`.

## Semantic-to-visual playbook

Choose by visual representability, not part of speech or CEFR level. These are candidate scene patterns, not automatic classifications or guarantees of success.

| Meaning group | Discriminating cue / scene pattern |
| --- | --- |
| Concrete object, spatial relation, action | Recognizable silhouette or unambiguous physical relation/action. E.g. folded umbrella with curved handle; cat between identical cushions; tilted pitcher pouring water into a glass. |
| Physical property | Show the property while intact or demonstrate its response under a relevant condition. For fragile, gently support a thin intact glass goblet beside a thick steel one; for brittle, contrast a dry twig snapping under bending with a fresh twig bending without breaking. Avoid substituting damage for susceptibility to damage. |
| Degree and quantity | Hold other attributes constant. For slightly, use two plain cylindrical cups of equal diameter with a small height difference and aligned bases. For barely, a truck succeeding in passing under a bridge with minimal positive clearance. For scarce, two shoppers with empty baskets reaching toward one remaining loaf on an otherwise empty shelf, not merely a rare object. |
| Intention and manner | Contrast the actor's gaze, goal and physical action. For accidentally, a sleeve knocks over a domino while the person reaches for a mug; for deliberately, a person looking at and pushing a domino with a finger. For reluctant, visibly uneasy posture while accepting an item, not refusing or fearing it. |
| Social attitude and cognition | Show decisive interaction or evidence, not an isolated expression. For arrogant, dismiss another person's offering while looking down on them; for infer, a person examines muddy pawprints leading to a dog with muddy paws; for skeptical, a doubtful reaction to a questionable claim and its evidence. |
| Abstract choice and memory | Establish a concrete choice, opportunity or emotional link. For integrity, voluntary payment at an unattended fruit stand, with an anchor establishing nobody was watching; for nostalgic, an older person holds a childhood object and a photograph of that same object. |
| Idioms and situational irony | Depict the figurative real-world situation with an anchor, never a literal pun. For spill the beans, one person whispers the location of a hidden surprise gift and the listener reacts; for cost an arm and a leg, payment of a disproportionately large sum for a small item. For break the ice or backfire, the anchor must establish prior tension or original intention and the scene must add evidence of the changed outcome; skip if it cannot. For ironic, use an unexpected outcome whose contrast is established by the anchor. |
| Time, frequency, logic, discourse | Default to NONE when a static scene cannot add evidence of the actual relation. E.g. rarely/occasionally are not spatial proportions; eventually is not simply a final state; although/consequently/unless are not just adjacent events; arguably/frankly are not standalone physical situations. Use contrasting sentences instead. |

Use multiple physical objects or states only when essential to clarify one sense, arranged in one coherent unframed scene. Do not combine unrelated targets or fabricate chronology with disconnected scenes.

## Art direction — Soft 3D Clay Miniature only

Keep prompts affirmative and concise. Apply palette colors to clothing, props and furnishings; preserve natural skin, animal, food and meaning-critical material colors.

> Single isolated soft 3D matte clay miniature vignette, square 1:1 canvas, centered compact composition with generous clean pure white margins on every side, smooth rounded stylized forms, soft studio lighting, subtle grounding shadow. Use 2–3 colors from warm terracotta, sage green, mustard yellow and deep navy, plus natural or meaning-critical colors. Flat pure white background, completely wordless.

Apply the Actor Gate: for object-only scenes, specify no people or hands; if people are essential, specify distinct appearance and natural expressive poses. Specify plain undecorated surfaces for controlled comparisons. Frame complete essential subjects with breathing room; enforce prohibited elements at QA rather than repeating layout-trigger nouns in prompts.

## Acceptance gates

Inspect actual rendered pixels, not captions or worker self-assessment. No image is accepted until both gates pass.

**Semantic QA**
- Match the selected sense, exact approved scene, required cues and anchor. Verify that neither a missing action nor an added element changes the intended reading.
- For DIRECT, test with the target hidden and without the anchor; identify the meaning and rule out the closest competitor. For CONTEXTUAL, use the masked anchor plus image and compare with the masked anchor alone; require useful visual evidence, not merely a decoration for a sentence that already explains the meaning. Judge whether the illustration adds clarification; answer accuracy alone does not measure learning or retention.
- For idioms, verify the figurative reading. For subtle relations, do not assume that a static endpoint establishes intent, chronology or causality absent the anchor.
- An evaluator with access to the answer cannot claim a blind test. When validating an ambiguous case or benchmarking a method, use an independent evaluator without the target or semantic mapping; report the available evidence and uncertainty. Do not claim human learning effectiveness from AI evaluations.

**Render QA**
- Exactly one independently verified standalone square image per selected sense. Reject composites, frames, dividing lines, rectangular crops, missing/duplicate/misbound outputs.
- Preserve the requested physical scene and required actors; no unrelated props, repeated mascots, cloned cross-sense objects or unrequested people/hands.
- Essential cues readable at thumbnail size, clean generous margins, no clipped essential subjects, no distracting decoration.
- Consistent Soft 3D Clay style, natural or meaning-critical colors, pure white background, completely wordless. Reject text, logos, watermarks, answer leakage, UI symbols (arrows, checks, X marks) and comic effects (sparks, exclamation marks, sweat drops, motion lines, thought bubbles).
- Separate generation/capture completeness from acceptance. A repeatability claim requires independently generated results with the same frozen prompts and the same acceptance gates; report failures and denominator, not a guarantee from a small sample.
