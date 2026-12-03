# AGENTS.md — Vocabulary Illustration

## Workflow

1. **Resolve sense:** Identify the exact meaning, usage context and closest competing words.
2. **Gate imageability (`DIRECT`, `CONTEXTUAL`, `NONE`):**
   - Stop with `NONE` for pure grammatical, modal or discourse words (*even, merely, indeed, at all, whatsoever, hypothetically*)—provide a minimal-pair sentence instead of an image.
   - For `CONTEXTUAL` senses (logic, idioms, subtle attitudes, abstract concepts), write a short anchor sentence first and illustrate that exact situation.
3. **Run Visual Reasoning before prompting:**
   - **Actor Gate (no people by default):** Ask whether an isolated object or miniature scene without people conveys the sense clearly. If yes, omit humans and explicitly require an object-only scene (`no people, no hands`). Include humans only when intention, emotion, social interaction or human action is strictly required, keep scenes to at most 2 characters when possible (use a tight medium shot if 3 are unavoidable), and vary character appearance across words so no mascot repeats.
   - **Blind Guessing Test:** Ask what word an uninformed viewer would guess first with the target hidden. If a broader word wins (e.g., *boy* or *plant* instead of the target sense), redesign for sharper contrast or downgrade to `CONTEXTUAL`.
4. **Enforce Prompt Hygiene (prevent answer leakage & collage bleed):**
   - Describe **only visible physical subjects, actions, materials and spatial layout**—never put the target word, definition, part of speech, numbering (`1.`, `Case 2`, `2/6`), or words like `vocabulary`, `flashcard`, `collection`, `series`, `set`, `batch`, `sheet`, `grid`, `collage` or `panel` inside the image prompt (even negated—naming layout nouns triggers them).
   - Always pass explicit square dimensions (`1:1` / `1024x1024`) via tool parameters.
5. **Enforce Zero Cross-Word Referencing & Execution Isolation:**
   - **Pure text-to-image per word:** Every distinct vocabulary word MUST be generated from scratch as an independent text-to-image call. **Never attach, pass or reference a previously generated word's image (`referenced_image_ids`) for style consistency**—image generators treat references as image-to-image edits and will clone the previous object, pose or layout across unrelated words. Rely solely on the text Art Direction suffix to keep style consistent.
   - **Chat UI (2-phase flow):** For multi-word requests, use Phase 1 to output the semantic analysis, anchor sentences and clean standalone prompts first. In Phase 2, issue up to 6 independent fresh text-to-image calls (1 call = 1 sense = 1 `1:1` image) with zero cross-word references. If shared thread context still causes collages or leaked text, switch to 1 image per turn in a fresh thread.
   - **Stateless API / Batch export:** When asked for batch automation, emit clean JSON (`word`, `classification`, `anchor_sentence`, `image_prompt`) so each prompt runs as an isolated `1:1` API call.
6. **Inspect and cap retries:** Check rendered pixels against the acceptance gate. Retry only rejected or missing senses (max 2 retries per sense). Only reference an image when making a minor fix to that *exact same word*; after any collage, text-leak, object-cloning or mascot-leak failure, regenerate from scratch with no reference image. If it still fails, downgrade `DIRECT` → `CONTEXTUAL` → `NONE`.

## Semantic-to-visual playbook

Choose by visual representability, not part of speech or CEFR level.

| Meaning group | Use | People? | How to design the scene | Example concept |
| --- | --- | --- | --- | --- |
| Concrete object | DIRECT | No | Recognizable silhouette, material, distinctive parts | Folded terracotta umbrella with curved wooden handle. |
| Spatial relation | DIRECT | No | Minimal reference objects with unambiguous placement | Small clay cat curled between two identical cushions. |
| Physical property | DIRECT | No | Observable surface, behavior or controlled comparison; use 2 contrasting palette colors for tangled or overlapping forms | Two cords—deep navy and terracotta—twisted tightly into an interlocking mass (*tangled*). |
| Action | DIRECT | Only if needed | Clear actor/tool interaction and unmistakable motion | Tilted ceramic pitcher pouring a clean stream into a glass. |
| Degree / comparison (*barely, slightly, extremely*) | DIRECT / CONTEXTUAL | No | Extreme physical clearance or matched objects varying on one trait | Miniature delivery van passing under a low stone arch with a sliver of clearance (*barely*). |
| Frequency / time (*rarely, frequently, eventually*) | CONTEXTUAL | No | 4–5 identical objects arranged left-to-right; place outliers **off-center** (never dead center, which reads as *unique*) | Five identical terracotta pots in a row: four plain leafy plants, only the fourth blooming red (*rarely*). |
| Logic / cause / exception (*unless, although, consequently*) | CONTEXTUAL | Prefer no | Anchor to a short sentence; arrange cause and effect along a **diagonal depth line** to fill the square | Soccer ball shattering a windowpane in the upper left, glass shards landing in a flowerpot in the lower right (*consequently*). |
| Intention & manner (*accidentally, deliberately, reluctantly*) | DIRECT / CONTEXTUAL | Yes | Lock meaning with **gaze direction + body posture**, not just the action | Looking away while an elbow knocks over a mug (*accidentally*) vs. staring at the mug while one finger pushes it off the edge (*deliberately*). |
| Attitude & near-synonym nuance (*arrogant, ironic, sarcastic*) | CONTEXTUAL | Varies | Show situational irony or bystander reactions, never an isolated pose | Miniature fire truck with its own engine hood on fire and smoking (*ironic*); figure flaunting a trophy while two bystanders grimace and turn away (*arrogant*). |
| Cognition, social & abstract (*infer, integrity, nostalgic*) | CONTEXTUAL | Varies | Combine **trigger + observable evidence + consequence** on a diagonal layout so details stay large | Tipped blue paint can in the lower left with wet pawprints leading diagonally to a sage sofa in the upper right (*infer*). |
| Idioms (*break the ice, under the weather, cold feet*) | CONTEXTUAL | Yes | **Never illustrate literally**; depict the figurative real-life situation with a sentence | Person wrapped in a cozy blanket with a red nose beside tissues and hot tea (*under the weather*). |
| Discourse / modal / negative emphasis (*even, merely, indeed, whatsoever*) | NONE | No | Do not generate an image; teach with contrasting minimal-pair sentences | *whatsoever*: "I have no doubts." vs. "I have no doubts whatsoever." |

Use multiple states only when essential to clarify one sense, placed cleanly in open white space without frames or dividers. Never combine unrelated vocabulary targets.

## Art direction

Keep image prompts **affirmative and concise**—enforce negative bans at the Acceptance Gate rather than listing forbidden layout nouns inside the prompt. Apply the palette colors to clothing, props and furnishings; keep animals, skin tones and food in natural colors (never tint animals unnaturally, such as a green cat).

**Default style — Soft 3D Clay Miniature:**

> Single isolated soft 3D matte clay miniature vignette, centered in generous pure white space, smooth rounded stylized forms, clean studio softbox lighting, soft subtle grounding shadow. Use 2–3 colors from a warm terracotta, sage green, mustard yellow and deep navy palette, plus natural or meaning-critical colors when needed. Flat pure white background, clean blank margins, completely wordless.

**Alternative style — Editorial 2D** (only when flat 2D is explicitly requested):

> Single isolated contemporary editorial book illustration, centered in generous pure white space, rounded organic geometry, lineless silhouettes, selective deep navy details, subtle matte paper grain inside colored shapes only, restrained layered shading, soft grounding shadow. Use 2–3 colors from a warm terracotta, sage green, mustard yellow and deep navy palette, plus natural or meaning-critical colors when needed. Flat pure white background, clean blank margins, completely wordless.

**Actor Gate modifier (mandatory):**
- **No people needed (default):** append `object-only scene, no people, no hands`.
- **People essential:** append `expressive natural pose, distinct character appearance` and specify fresh clothing, age and hair so no mascot repeats.

**Reference policy (strict):**
- **No cross-word references:** Never pass a previous vocabulary word's image as a style reference; style consistency comes strictly from the text art direction suffix.
- **Same-word edits only:** Referencing an existing image is allowed only to fix a minor detail on that exact same word, and never after a collage, text-leak, object-cloning or mascot-leak failure.

## Acceptance gate

Inspect rendered pixels—never approve from captions. Reject any output that fails:

- Correct target sense and classification; passes the Blind Guessing Test for `DIRECT` images.
- No unrequested people, hands, cloned objects from prior words or repeated mascot characters.
- Essential cues large and legible at small display sizes (avoid tiny horizontal strips or ambiguous dead-center symmetry for frequency).
- Natural coloring on animals, skin and food; idioms depict figurative meaning, never literal puns.
- Single standalone `1:1` scene—reject any collage, grid, multi-panel layout, dividing lines or rectangular crop.
- Consistent style, palette, proportions and flat pure white background (not cream or off-white).
- Completely wordless—reject any text, target-word answer leakage, logos, watermarks, thought bubbles, checkmarks, X marks or arrows.
