# AGENTS.md — Vocabulary Illustration

## Workflow

1. **Resolve sense:** Identify the exact meaning, usage context and closest competing words.
2. **Gate imageability (`DIRECT`, `CONTEXTUAL`, `NONE`):**
   - Stop immediately with `NONE` for pure grammatical, modal or discourse words (*even, merely, indeed, at all, hypothetically*)—supply a minimal-pair sentence instead of an image.
   - For `CONTEXTUAL` senses (logic, idioms, subtle attitudes, abstract concepts), write a short anchor sentence first and illustrate that exact situation.
3. **Run Visual Reasoning before prompting:**
   - **Actor Gate (no people by default):** Ask whether an isolated object or miniature scene without people conveys the sense clearly. If yes, forbid people explicitly (`no people, no human characters, no hands`). Include humans only when intention, emotion, social interaction or human action is strictly required, and vary character appearance across words so no mascot repeats.
   - **Blind Guessing Test:** Ask what word an uninformed viewer would guess first with the target hidden. If a broader word wins (e.g., *boy* or *plant* instead of the target sense), redesign for sharper contrast or downgrade to `CONTEXTUAL`.
4. **Build and run independent prompts:** Describe one concrete observable scene using the playbook below, append the selected art direction suffix, and never put `collection`, `series`, `set`, `batch` or `sheet` inside the prompt. Issue **1 tool call = 1 sense = 1 square `1:1` (`1024x1024`) output**, passing square dimensions via tool parameters. Limit review rounds to at most 6 separate calls and reduce on drift.
5. **Inspect and cap retries:** Check rendered pixels against the acceptance gate. Retry only rejected or missing senses (max 2 retries per sense). After a layout, grid or mascot-leak failure, regenerate from scratch with no reference image. If it still fails, downgrade `DIRECT` → `CONTEXTUAL` → `NONE`.

## Semantic-to-visual playbook

Choose by visual representability, not part of speech or CEFR level.

| Meaning group | Use | People? | How to design the scene | Example concept |
| --- | --- | --- | --- | --- |
| Concrete object | DIRECT | No | Recognizable silhouette, material, distinctive parts | Folded terracotta umbrella with curved wooden handle. |
| Spatial relation | DIRECT | No | Minimal reference objects with unambiguous placement | Small clay cat curled between two identical cushions. |
| Physical property | DIRECT | No | Observable surface, behavior or controlled comparison | Thin glass cup cracking under light pressure. |
| Action | DIRECT | Only if needed | Clear actor/tool interaction and unmistakable motion | Tilted ceramic pitcher pouring a clean stream into a glass. |
| Degree / comparison (*barely, slightly, extremely*) | DIRECT / CONTEXTUAL | No | Extreme physical clearance or matched objects varying on one trait | Miniature delivery van passing under a low stone arch with a sliver of clearance (*barely*). |
| Frequency / time (*rarely, frequently, eventually*) | CONTEXTUAL | No | 3–5 identical objects arranged side by side showing pattern or progression | Five identical terracotta pots in a row: four plain leafy plants, only one blooming red (*rarely*). |
| Logic / cause / exception (*unless, although, consequently*) | CONTEXTUAL | Prefer no | Anchor to a short sentence; depict clear cause, obstacle or condition | Soccer ball shattering a windowpane, glass shards landing in a flowerpot below (*consequently*). |
| Intention & manner (*accidentally, deliberately, reluctantly*) | DIRECT / CONTEXTUAL | Yes | Lock meaning with **gaze direction + body posture**, not just the action | Looking away while an elbow knocks over a mug (*accidentally*) vs. staring at the mug while one finger pushes it off the edge (*deliberately*). |
| Attitude & near-synonym nuance (*arrogant, ironic, sarcastic*) | CONTEXTUAL | Varies | Show situational irony or bystander reactions, never an isolated pose | A miniature fire truck with its own engine hood on fire and smoking (*ironic*); a figure flaunting a trophy while two bystanders grimace and turn away (*arrogant*). |
| Cognition, social & abstract (*infer, integrity, nostalgic*) | CONTEXTUAL | Varies | Combine **trigger + observable evidence + consequence** | Paint-stained cat pawprints leading from a tipped paint can to a sofa (*infer*); an older person holding a worn wooden toy plane with a quiet wistful smile (*nostalgic*). |
| Idioms (*break the ice, under the weather*) | CONTEXTUAL | Yes | **Never illustrate literally**; depict the figurative real-life situation with a sentence | Person wrapped in a cozy blanket with a red nose beside tissues and hot tea (*under the weather*). |
| Discourse / modal / negative emphasis (*even, merely, indeed, at all*) | NONE | No | Do not generate an image; teach with contrasting example sentences | *merely*: "It isn't broken; it's merely scratched." |

Use multiple states only when essential to clarify one sense, spaced cleanly side by side in open white space without panels, borders or dividing lines. Never combine unrelated vocabulary targets. Avoid generic gestures, thought bubbles, checkmarks, red X icons, arrows and literal idiom visuals.

## Art direction

**Default style — Soft 3D Clay Miniature** (prioritizes objects and dioramas; keeps the clean stylized 3D look without defaulting to characters):

> Single standalone soft 3D matte clay miniature render, one centered scene, smooth rounded stylized forms, clean studio softbox lighting, soft subtle grounding shadow. Use 2–3 colors from a cohesive warm terracotta, sage green, mustard yellow and deep navy palette, plus meaning-critical colors when needed. Deliberate negative space, isolated on a flat solid pure white background with no background texture. Single image only—no grid, collage, sheet, storyboard, panels, dividing lines, thought bubbles, checkmarks, arrows, text, labels, logos, frames or watermarks.

**Alternative style — Editorial 2D** (use only when flat 2D illustration is requested):

> Single standalone editorial book illustration, one centered scene, rounded organic geometry, lineless silhouettes, selective deep navy details. Use 2–3 colors from a cohesive warm terracotta, sage green, mustard yellow and deep navy palette, plus meaning-critical colors when needed. Subtle matte paper grain strictly inside colored shapes, restrained layered shading, soft grounding shadows. Deliberate negative space, isolated on a flat solid pure white background with no background texture. Single image only—no grid, collage, sheet, storyboard, panels, dividing lines, thought bubbles, checkmarks, arrows, text, labels, logos, frames or watermarks.

**Actor Gate prompt modifier (mandatory):**
- **No people needed (default):** append `no people, no human characters, no hands`.
- **People essential:** append `expressive natural pose, distinct character appearance` and specify fresh clothing/age/hair so no mascot carries over between words.

**Reference image rules:**
- Only reference a single validated square image that already passed the acceptance gate.
- Never pass a character-containing image as a style reference when generating a no-people object/diorama scene (prevents mascot leakage).
- Never reference a grid, collage, multi-panel or failed image; regenerate from scratch on retry.

## Acceptance gate

- Correct target sense and classification; passes the Blind Guessing Test for `DIRECT` images.
- No unrequested people, hands or repeated mascot characters.
- Essential cues legible at small display sizes; idioms depict figurative meaning, not literal objects.
- Single standalone square (`1:1`) scene—reject any grid, contact sheet, collage or rectangular layout.
- Consistent style, palette, proportions and flat pure white background (not cream or off-white).
- No answer leakage, unintended text, thought bubbles, UI icons (checkmarks, X marks, arrows), panel borders or visual defects.
- Every requested independent output accounted for.

Judge rendered images, not captions.
