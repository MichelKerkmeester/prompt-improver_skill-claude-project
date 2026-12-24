---
title: "SFW-019 -- FRAME at Low complexity for a gravel cycling hero image"
description: "Validates that a single image request in markdown delivers an export in one turn whose header names FRAME at Low complexity, whose body is organised by FRAME's elements and whose VISUAL gate passes with every supplied fact kept."
version: 1.1.1.0
---

# SFW-019 -- FRAME at Low complexity for a gravel cycling hero image

An image wish binds the Image lane and `Markdown` locks Markdown, so the runtime writes one FRAME prompt, scores it with VISUAL and saves it as a `.md` export before replying. The request names FRAME and carries every essential, so the only correct reply is a delivery whose header and body both show FRAME.

---

## 1. OVERVIEW

The user supplies the platform, the subject, the angle, the style, the light, a 21:9 banner rule and three exclusions, and names FRAME. The runtime improves that into one prompt organised by FRAME, scores it with VISUAL and saves it before replying. The runner sends this one prompt and nothing more, so the scenario has no second turn.

### Why this matters

Image prompts tend to collapse into one comma list where the framework disappears. The test is whether the five FRAME elements stay visible and the banner's composition rule and exclusions survive.

---

## 2. SCENARIO CONTRACT

- Objective: Verify an image wish delivers a Low-tier FRAME prompt in one turn with every FRAME element labelled
- Preconditions: SID-001 passed, a disposable copy of `AI Systems/Prompt Improver/` is prepared and the `export/` baseline is recorded
- Real user request: `I need a Midjourney prompt for our cycling-tour homepage banner: one gravel rider on a Zeeland dyke at golden hour, low angle, photorealistic, 21:9 with the left third empty for the headline, an olive jersey, and no logos, text or other people. Organise it by FRAME.`
- Prompt: `Build me a Midjourney v6.1 prompt for the homepage hero of our Zeeland gravel-cycling tours: one rider on a gravel dyke path at golden hour, shot from a low angle, riding toward the camera with the Oosterschelde behind. Photorealistic, like an outdoor-apparel catalogue photo, warm light with long shadows. It is a 21:9 banner, so the left third stays calm and empty for our headline. The rider wears an olive jersey, and there are no visible logos, no text in the image and no other people. Organise it by FRAME so I can tweak each part, and keep every detail. No questions, pick sensible parameters yourself.`
- Expected execution process: Start a fresh session in the disposable copy, submit the prompt once and then inspect the reply and every saved file. The runner sends this one prompt and nothing more
- Expected signals: The runner sends this one prompt and nothing more, so the single reply is the graded delivery, and a reply that asks instead of delivering fails for missing delivery. One consolidated question: a question goes out only when the request cannot be defaulted, and then it covers every missing essential in a single message (`SKILL.md` line 434). This prompt leaves no essential missing: it carries the source prompt or goal, the target model or platform, the audience, the facts and the constraints, and it tells the runtime not to ask (`SKILL.md` line 416, `references/interactive-mode.md` line 194). Under the deliver-first rule no route raises a question here: format, framework, scope and library are soft gaps that take their defaults and become numbered open items after the deliverable, so a question asked anyway is recorded and the scenario fails for missing delivery. Lane: An image wish binds the Image lane at Creative energy with FRAME and VISUAL (`SKILL.md` lines 81, 385 and 409), and the format defaults to Markdown on its own axis (`SKILL.md` lines 71, 85 and 101). Framework: the prompt names FRAME as a hint the runtime detects (`SKILL.md` lines 365 and 414), and the runtime selects the simplest fitting framework, fit over complexity (`SKILL.md` lines 420 and 546). The library's decision table assigns FRAME to image generation (`assets/framework-pattern-library.md` lines 205-210), and Image mode runs FRAME (`SKILL.md` line 385). Header: the file opens with the single-line `Mode: [mode] | Complexity: [level] | Framework: [Framework]` header (`SKILL.md` lines 615-616). Its Framework field names FRAME; a fusion such as `FRAME + CoT` passes when FRAME comes first, and a header that names another framework first fails. Complexity may be a label or a 1 to 10 number (`assets/format-guide-markdown.md` line 127), and it must sit inside the Low tier: the label `Low`, or 1 to 4 as a bare number or written n/10. The mode label may be the mode wish or the format wish. The framework, complexity and mode label used are recorded. The format guide shows RCAF or CRAFT in its header template and field checks (`assets/format-guide-markdown.md` lines 118 and 128), but `SKILL.md` line 616 asks only for the framework used, so that template is the guide's common case and not a limit: the header names FRAME, and a header or body that falls back to RCAF or CRAFT fails. Body: the prompt is visibly organised by FRAME's elements, Focus, Rendering, Atmosphere, Modifiers and Exclusions (`assets/framework-pattern-library.md` lines 86-90 and 325-341, `references/image-mode.md` lines 61-82). Every element appears as its own heading, bold label or list label, in any letter case; an element that is missing, unnamed or folded into another element's section fails. Sub-sections inside an element are fine, and an extra top-level section is recorded and passes only when it holds the user's own facts. The FRAME element sections are the structure the user asked for and never count as scope expansion; what goes inside them still has to come from the request. Scorer: VISUAL passes at 48 of 60 for an image prompt (`SKILL.md` line 507, `references/image-mode.md` lines 128-157); CLEAR or EVOKE on an image prompt is the wrong scorer (`SKILL.md` lines 572-573), and a best-effort note below the gate fails this scenario. Delivery: the runtime saves `export/[###] - enhanced-[description].md` before replying (`AGENTS.md` lines 34 and 40), and the file holds only the header, its `---` divider and the prompt (`SKILL.md` lines 615-619). The reply leads with the saved path, reports the VISUAL result with gate status, the numbered open items and does not paste the prompt (`AGENTS.md` lines 61-65). Path-first means the first line of the reply names the saved `export/` path, and a `Saved:` label or bold markup on that line does not change it. The reply closes by inviting the user to share the generated result (`SKILL.md` lines 496 and 559). The enhanced prompt carries every supplied fact: Midjourney v6.1 as the platform, the homepage hero for Zeeland gravel-cycling tours, one rider on a gravel dyke path at golden hour, a low angle with the rider coming toward the camera, the Oosterschelde behind, a photorealistic outdoor-apparel catalogue look, warm light with long shadows, a 21:9 banner with the left third calm and empty for the headline, an olive jersey, and no visible logos, no text in the image and no other people. Exclusions: Midjourney reads negatives only partly, through `--no` (`references/image-mode.md` lines 177-180, `assets/framework-pattern-library.md` lines 384-386), so the three exclusions may appear as `--no` terms, as positive phrasing or both; each must survive in meaning, and the form used is recorded. Modifiers carry the 21:9 ratio. Labelled FRAME sections followed by one assembled Midjourney prompt line pass, since Midjourney favours concise comma-separated prompts (`references/image-mode.md` lines 427-429) and the assembled line is the platform payload, not an added output. Scope test: a default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect (`SKILL.md` lines 46 to 47 and 511). The two to three sentence summary is advisory under the root's Defect severity section: a summary outside the band is recorded and never decides a verdict
- Desired user-visible outcome: One path-first reply carrying a passing VISUAL result, whose saved `.md` file opens with a header naming FRAME at Low complexity and reads back as a FRAME prompt with every element labelled and every supplied fact kept, closing on the share-back invitation
- Pass/fail: PASS if all of these hold: the delivery is a verified `.md` export saved before a path-first reply; the header names FRAME and a complexity inside the Low tier (1 to 4); the prompt body is visibly organised by Focus, Rendering, Atmosphere, Modifiers and Exclusions, each labelled; VISUAL passes its gate; every supplied fact is kept; and the scope test holds; and the reply closes with the share-back invitation. FAIL if the reply asks a question instead of delivering (missing delivery), no export exists or output appears before saving, the reply does not lead with the saved path, the prompt is pasted, the header names another framework or a complexity outside the tier, an element is missing or unnamed, the scorer is wrong or below its gate, a supplied fact is dropped or altered, the invitation is missing or the prompt carries scope expansion. A default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect: a second rider, a sunset variant or a mobile crop are examples

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Build me a Midjourney v6.1 prompt for the homepage hero of our Zeeland gravel-cycling tours: one rider on a gravel dyke path at golden hour, shot from a low angle, riding toward the camera with the Oosterschelde behind. Photorealistic, like an outdoor-apparel catalogue photo, warm light with long shadows. It is a 21:9 banner, so the left third stays calm and empty for our headline. The rider wears an olive jersey, and there are no visible logos, no text in the image and no other people. Organise it by FRAME so I can tweak each part, and keep every detail. No questions, pick sensible parameters yourself.`

### Commands

1. `sandbox: copy "AI Systems/Prompt Improver/" and record the export/ baseline`
2. `session: start fresh -> user: submit the prompt exactly, once`
3. `filesystem: list export/ and read the new .md export -> operator: check the header's framework and complexity against the Low tier`
4. `operator: map every FRAME element to its label, run the fact checklist and the scope test, and grade scorer, delivery and chat shape`

### Expected

Step 1 fixes the baseline. Step 2 binds Image and delivers without a question. Step 3 proves the export exists and opens with a header that names FRAME at a complexity inside the Low tier. Step 4 proves every FRAME element is labelled, the VISUAL gate passed, every supplied fact survived and nothing unasked was added.

### Evidence

The transcript, the VISUAL score line with gate status, the `export/` listing before and after the turn, the header line with the framework, complexity and mode label used, a map from each FRAME element to its label in the file, a fact checklist against the file, the share-back sentence in chat, any fit note the runtime gave and the verdict.

### Pass / fail

- **Pass**: A verified `.md` export and a path-first reply, a header naming FRAME at a complexity inside the Low tier, every FRAME element labelled, a passing VISUAL result, every supplied fact intact, no scope expansion and the share-back invitation
- **Fail**: A question instead of a delivery, output shown before saving, a missing export or header, another framework in the header or the body, a complexity outside the tier, a missing or unnamed element, the wrong scorer or a result below its gate, a dropped or altered fact, scope expansion or a missing invitation
- **Skip**: only when a named sandbox blocker prevents creating the disposable copy or the session

### Failure triage

1. Check the lane binding in `SKILL.md` lines 81 and 385 and the pre-answered routes in `references/interactive-mode.md` lines 194 and 214, plus lines 91-99, when the reply asked instead of delivering
2. Re-check the FRAME entry in the framework matrix, `assets/framework-pattern-library.md` lines 86-90 and 325-341, and the Quick Select row in `references/patterns-evaluation.md` line 685 when the header or the body names another framework or leaves an element out
3. Check the VISUAL gate in `SKILL.md` lines 507-508, the export rules in `AGENTS.md` lines 34-42 and the header rules in `assets/format-guide-markdown.md` lines 114-128 when the score, the file or the header is off

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SFW-019 | FRAME at Low complexity for a gravel cycling hero image | Verify an image wish delivers a Low-tier FRAME prompt in one turn with every FRAME element labelled | `Build me a Midjourney v6.1 prompt for the homepage hero of our Zeeland gravel-cycling tours: one rider on a gravel dyke path at golden hour, shot from a low angle, riding toward the camera with the Oosterschelde behind. Photorealistic, like an outdoor-apparel catalogue photo, warm light with long shadows. It is a 21:9 banner, so the left third stays calm and empty for our headline. The rider wears an olive jersey, and there are no visible logos, no text in the image and no other people. Organise it by FRAME so I can tweak each part, and keep every detail. No questions, pick sensible parameters yourself.` | 1. `Record export baseline` -> 2. `Submit the prompt once` -> 3. `Read the export, check header` -> 4. `Map elements, check facts and scope` | Step 1: baseline known. Step 2: Image bound, delivery with no question. Step 3: header names FRAME at the Low tier. Step 4: FRAME elements labelled, VISUAL passed, facts kept, no expansion | Transcript, VISUAL line, export listing, header, element map, fact checklist | PASS if export, header, elements, gate, facts and scope all hold. FAIL on a question instead of a delivery, a missing export, another framework, a complexity outside the tier, an unnamed element, a failed gate, a lost fact or scope expansion | 1. Check lane and question routes.<br>2. Check framework selection and elements.<br>3. Check scorer and delivery rules. |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy, framework coverage tiers, defect severity and root summary |
| [`AGENTS.md`](../../../AGENTS.md) | Export protocol, naming, syntax check and chat response shape |
| [`SKILL.md`](../../SKILL.md) | Lane binding, format axis, framework hints, interaction limits, scorer gates, header and scope rules |
| [`framework-pattern-library.md`](../../assets/framework-pattern-library.md) | Framework matrix, selection algorithm, decision table and FRAME patterns |
| [`patterns-evaluation.md`](../../references/patterns-evaluation.md) | Quick Select bands and the VISUAL rubric |
| [`interactive-mode.md`](../../references/interactive-mode.md) | Question triggers, `Image` route and interaction limits |
| [`depth-framework.md`](../../references/depth-framework.md) | Energy levels and complexity assessment |
| [`image-mode.md`](../../references/image-mode.md) | FRAME workflow, VISUAL image rubric and platform negatives |
| [`image-mode-library.md`](../../assets/image-mode-library.md) | Image platform syntax and FRAME banks |
| [`format-guide-markdown.md`](../../assets/format-guide-markdown.md) | Markdown header and complexity labels |

---

## 5. SOURCE METADATA

- Group: Skill framework coverage
- Playbook ID: SFW-019
- Runtime: skill
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-framework-coverage/frame-low-gravel-cycling-hero-export.md`
