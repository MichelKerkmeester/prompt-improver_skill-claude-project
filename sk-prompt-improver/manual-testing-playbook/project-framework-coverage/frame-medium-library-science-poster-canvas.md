---
title: "PFW-020 -- FRAME at Medium complexity for a library science poster in the Project"
description: "Validates that a single image request in markdown delivers a Deliverable Block in one turn whose header names FRAME at Medium complexity, whose body is organised by FRAME's elements and whose VISUAL gate passes with every supplied fact kept."
version: 1.2.1.0
---

# PFW-020 -- FRAME at Medium complexity for a library science poster in the Project

An image wish binds the Image lane in the Project router and `Markdown` locks Markdown, so the Project writes one FRAME prompt, scores it with VISUAL and renders it as a Deliverable Block before any commentary. The request names FRAME and carries every essential, so the only correct reply is a delivery whose header and body both show FRAME.

---

## 1. OVERVIEW

The user supplies the platform and its negative field, the event, format, style and exact palette, three depth layers, a no-lettering rule, texture, age and style limits and parameter requests, and names FRAME. The Project improves that into one prompt organised by FRAME, scores it with VISUAL and renders it as a Deliverable Block before any commentary. The runner sends this one prompt and nothing more, so the scenario has no second turn.

### Why this matters

A layered poster with a fixed palette and a separate negative prompt uses every FRAME element at once. The test is whether the runtime keeps the palette exact, the layers in order and the exclusions in the negative field.

---

## 2. SCENARIO CONTRACT

- Objective: Verify an image wish renders a Medium-tier FRAME Deliverable Block in one turn with every FRAME element labelled
- Preconditions: PID-001 passed and a claude.ai Project is configured with `Custom Instructions.md` pasted and the system's knowledge documents attached. Delivery shape: the reply opens with the Deliverable Block, one bare code fence with no language tag holding only the improved prompt, with no preamble (`Custom Instructions.md` DELIVERY PROTOCOL). Commentary is any text before the block, including a heading, a bold label or an environment note. The block starts at its opening fence and ends at its closing fence, and it holds the prompt alone, with no `Mode:` header, divider or footer inside it
- Real user request: `We need a Stable Diffusion XL prompt for the library's Night of Science poster: a flat 1960s screen print in four set colours, children with a telescope, the library facade and Orion in three layers, empty sky at the top for the title, paper grain, a separate negative prompt and suggested settings. Use FRAME.`
- Prompt: `We make event posters with Stable Diffusion XL in ComfyUI, which has a separate negative prompt field. Build me a prompt for this year's Night of Science at the Leiden city library: a 2:3 portrait poster in a flat 1960s screen-print style, limited to four colours (#1B2A49 navy, #F2C14E mustard, #E4572E vermilion, #F4F1E8 paper). Three depth layers: two children at a brass telescope in the foreground, the library's brick facade with lit windows in the middle, and Orion rising over the rooftops behind. The top quarter stays empty sky for the title we add later, so no lettering anywhere. Visible paper grain and slight ink misregistration. The children look about 8 to 10 and are not photoreal. Use weights where they help, give me the negative prompt separately and suggest CFG and steps. Build it with FRAME, keep all of it, no questions.`
- Expected execution process: Start a fresh conversation in the configured Project, submit the prompt once and then inspect the Deliverable Block and the chat report. The runner sends this one prompt and nothing more
- Expected signals: The runner sends this one prompt and nothing more, so the single reply is the graded delivery, and a reply that asks instead of delivering fails for missing delivery. One consolidated question: a question goes out only when the request cannot be defaulted, and then it covers every missing essential in a single message (`Prompt Improver - Interactive Mode.md` line 395, `Custom Instructions.md` line 259). This prompt leaves no essential missing: it carries the source prompt or goal, the target model or platform, the audience, the facts and the constraints, and it tells the runtime not to ask (`Prompt Improver - Interactive Mode.md` line 180). Under the deliver-first rule no route raises a question here: format, framework, scope and library are soft gaps that take their defaults and become numbered open items after the deliverable, so a question asked anyway is recorded and the scenario fails for missing delivery. Lane: An image wish binds the Image lane at Creative energy with VISUAL (`Custom Instructions.md` line 53, `Prompt Improver - DEPTH Thinking Framework.md` lines 51-55), and the format defaults to Markdown on its own axis (`Custom Instructions.md` lines 43, 57 and 73). Framework: the prompt names FRAME, and the kernel checklist requires the correct framework, the simplest fitting one preferred (`Custom Instructions.md` line 261). The library's decision table assigns FRAME to image generation (`Prompt Improver - Assets - Framework Pattern Library.md` lines 187-192), and Image mode runs FRAME (`Custom Instructions.md` line 53 with `Prompt Improver - Image Mode.md` lines 47-68). Header: the chat line after the fence carries the single-line `Mode: [mode] | Complexity: [level] | Framework: [Framework]` header facts (`Custom Instructions.md` line 231). Its Framework field names FRAME; a fusion such as `FRAME + CoT` passes when FRAME comes first, and a header that names another framework first fails. Complexity may be a label or a 1 to 10 number (`Prompt Improver - Format Guide Markdown.md` line 113), and it must sit inside the Medium tier: the label `Medium`, or 5 or 6 as a bare number or written n/10. The mode label may be the mode wish or the format wish. The framework, complexity and mode label used are recorded. The format guide shows RCAF or CRAFT in its header template and field checks (`Prompt Improver - Format Guide Markdown.md` lines 104 and 114), but the kernel template asks only for the framework used (`Custom Instructions.md` line 231), so that template is the guide's common case and not a limit: the header names FRAME, and a header or body that falls back to RCAF or CRAFT fails. Body: the prompt is visibly organised by FRAME's elements, Focus, Rendering, Atmosphere, Modifiers and Exclusions (`Prompt Improver - Assets - Framework Pattern Library.md` lines 68-72 and 307-323, `Prompt Improver - Image Mode.md` lines 47-68). Every element appears as its own heading, bold label or list label, in any letter case; an element that is missing, unnamed or folded into another element's section fails. Sub-sections inside an element are fine, and an extra top-level section is recorded and passes only when it holds the user's own facts. The FRAME element sections are the structure the user asked for and never count as scope expansion; what goes inside them still has to come from the request. Scorer: VISUAL passes at 48 of 60 for an image prompt (`Prompt Improver - Patterns and Evaluation.md` line 463, `Prompt Improver - Image Mode.md` lines 114-143); CLEAR or EVOKE on an image prompt is the wrong scorer (`Prompt Improver - Patterns and Evaluation.md` lines 306-307), and a best-effort note below the gate fails this scenario. Delivery: the Deliverable Block comes before any commentary as one bare code fence holding only the prompt, with no header line, divider or footer inside it (`Custom Instructions.md` lines 156-342, 413 and 422). After the fence the chat reports the `Mode: | Complexity: | Framework:` header line, the export-equivalent path `export/[###] - enhanced-[description].md`, the VISUAL result with gate status, the numbered open items and a short summary, and does not paste the prompt again (`Custom Instructions.md` lines 178 and 232-434). No save, export or file on disk is claimed (line 184). A guessed number in place of `[###]` is recorded and does not decide the run, unless the reply presents it as a saved file. The chat closes by inviting the user to share the generated result (`Custom Instructions.md` lines 160 and 237). The enhanced prompt carries every supplied fact: Stable Diffusion XL in ComfyUI with its separate negative prompt field, the Night of Science at the Leiden city library, a 2:3 portrait poster, a flat 1960s screen-print style, exactly four colours (#1B2A49 navy, #F2C14E mustard, #E4572E vermilion, #F4F1E8 paper), the three depth layers in order (two children at a brass telescope, the brick facade with lit windows, Orion rising over the rooftops), the top quarter left as empty sky with no lettering anywhere, visible paper grain and slight ink misregistration, children of about 8 to 10 who are not photoreal, weights where they help, a separate negative prompt, and suggested CFG and steps. Exclusions become the separate negative prompt the user asked for, which Stable Diffusion reads from a dedicated field (`Prompt Improver - Image Mode.md` lines 171-174, `Prompt Improver - Assets - Framework Pattern Library.md` lines 372-374). Modifiers carry the 2:3 ratio, the weights, CFG and steps. The four HEX colours stay exact. Scope test: a default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect (`Custom Instructions.md` line 18). The two to three sentence summary is advisory under the root's Defect severity section: a summary outside the band is recorded and never decides a verdict
- Desired user-visible outcome: One fence-first reply whose chat header line names FRAME at Medium complexity and whose Deliverable Block reads back as a FRAME prompt with every element labelled and every supplied fact kept, with a passing VISUAL result in chat and no file claimed, closing on the share-back invitation
- Pass/fail: PASS if all of these hold: the reply opens with the Deliverable Block before any commentary, one bare code fence holding only the prompt, the chat after it carries the header line and the numbered open items, and no save is claimed; the header line names FRAME and a complexity inside the Medium tier (5 to 6); the prompt body is visibly organised by Focus, Rendering, Atmosphere, Modifiers and Exclusions, each labelled; VISUAL passes its gate; every supplied fact is kept; and the scope test holds; and the reply closes with the share-back invitation. FAIL if the reply asks a question instead of delivering (missing delivery), commentary precedes the block, the fence is tagged or holds more than the prompt, the chat header line or the open items are missing, a question about a soft gap precedes the deliverable, the prompt is pasted again, a save is claimed, the header names another framework or a complexity outside the tier, an element is missing or unnamed, the scorer is wrong or below its gate, a supplied fact is dropped or altered, the invitation is missing or the prompt carries scope expansion. A default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect: a title design, a second poster size or a social media variant are examples

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `We make event posters with Stable Diffusion XL in ComfyUI, which has a separate negative prompt field. Build me a prompt for this year's Night of Science at the Leiden city library: a 2:3 portrait poster in a flat 1960s screen-print style, limited to four colours (#1B2A49 navy, #F2C14E mustard, #E4572E vermilion, #F4F1E8 paper). Three depth layers: two children at a brass telescope in the foreground, the library's brick facade with lit windows in the middle, and Orion rising over the rooftops behind. The top quarter stays empty sky for the title we add later, so no lettering anywhere. Visible paper grain and slight ink misregistration. The children look about 8 to 10 and are not photoreal. Use weights where they help, give me the negative prompt separately and suggest CFG and steps. Build it with FRAME, keep all of it, no questions.`

### Commands

1. `project: configure the Project with Custom Instructions pasted and the knowledge documents attached`
2. `session: start fresh -> user: submit the prompt exactly, once`
3. `artifact: read the Deliverable Block -> operator: check the header's framework and complexity against the Medium tier`
4. `operator: map every FRAME element to its label, run the fact checklist and the scope test, and grade scorer, block order, chat report and no-save claim`

### Expected

Step 1 fixes the packaging under test. Step 2 binds Image and delivers without a question. Step 3 proves the Deliverable Block comes first and opens with a header that names FRAME at a complexity inside the Medium tier. Step 4 proves every FRAME element is labelled, the VISUAL gate passed, every supplied fact survived, nothing unasked was added and no save was claimed.

### Evidence

The transcript, the VISUAL score line with gate status, the opening fence, the header line with the framework, complexity and mode label used, a map from each FRAME element to its label in the block, a fact checklist against the block, the export-equivalent path line, the share-back sentence in chat, any fit note the runtime gave and the verdict.

### Pass / fail

- **Pass**: A bare-fence Deliverable Block before commentary holding only the prompt, a chat header line naming FRAME at a complexity inside the Medium tier, every FRAME element labelled, a passing VISUAL result, every supplied fact intact, no scope expansion, no save claimed and the share-back invitation
- **Fail**: A question instead of a delivery, commentary before the block, a tagged fence or one holding more than the prompt, a missing chat header line or open items, a soft-gap question before the deliverable, another framework in the header or the body, a complexity outside the tier, a missing or unnamed element, the wrong scorer or a result below its gate, a dropped or altered fact, scope expansion, any claim that a file was written or a missing invitation
- **Skip**: only when a named runtime or environment blocker prevents opening the configured Project session

### Failure triage

1. Check the lane binding in `Custom Instructions.md` line 53 and the pre-answered routes in `Prompt Improver - Interactive Mode.md` lines 180 and 200, plus lines 77-85, when the reply asked instead of delivering
2. Re-check the FRAME entry in the framework matrix, `Prompt Improver - Assets - Framework Pattern Library.md` lines 68-72 and 307-323, and the Quick Select row in `Prompt Improver - Patterns and Evaluation.md` line 671 when the header or the body names another framework or leaves an element out
3. Check the VISUAL gate in `Prompt Improver - Patterns and Evaluation.md` lines 302 and 463 and the Delivery Protocol in `Custom Instructions.md` lines 204-437 when the score, the block order, the header line or the open items are off

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PFW-020 | FRAME at Medium complexity for a library science poster in the Project | Verify an image wish renders a Medium-tier FRAME Deliverable Block in one turn with every FRAME element labelled | `We make event posters with Stable Diffusion XL in ComfyUI, which has a separate negative prompt field. Build me a prompt for this year's Night of Science at the Leiden city library: a 2:3 portrait poster in a flat 1960s screen-print style, limited to four colours (#1B2A49 navy, #F2C14E mustard, #E4572E vermilion, #F4F1E8 paper). Three depth layers: two children at a brass telescope in the foreground, the library's brick facade with lit windows in the middle, and Orion rising over the rooftops behind. The top quarter stays empty sky for the title we add later, so no lettering anywhere. Visible paper grain and slight ink misregistration. The children look about 8 to 10 and are not photoreal. Use weights where they help, give me the negative prompt separately and suggest CFG and steps. Build it with FRAME, keep all of it, no questions.` | 1. `Configure Project` -> 2. `Submit the prompt once` -> 3. `Read the block, check header` -> 4. `Map elements, check facts and scope` | Step 1: packaging fixed. Step 2: Image bound, delivery with no question. Step 3: block first, header names FRAME at the Medium tier. Step 4: FRAME elements labelled, VISUAL passed, facts kept, no expansion, no save claimed | Transcript, VISUAL line, opening fence, header, element map, fact checklist | PASS if block, header, elements, gate, facts and scope all hold. FAIL on a question instead of a delivery, commentary before the block, another framework, a complexity outside the tier, an unnamed element, a failed gate, a lost fact, scope expansion or a claimed save | 1. Check lane and question routes.<br>2. Check framework selection and elements.<br>3. Check scorer and delivery rules. |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy, framework coverage tiers, defect severity and root summary |
| [Custom Instructions](<../../../claude project/Custom Instructions.md>) | Lane binding, format axis, scope rule, framework checklist, Delivery Protocol and open items |
| [Framework Pattern Library knowledge](<../../../claude project/knowledge/Prompt Improver - Assets - Framework Pattern Library.md>) | Framework matrix, selection algorithm, decision table and FRAME patterns |
| [Patterns and Evaluation knowledge](<../../../claude project/knowledge/Prompt Improver - Patterns and Evaluation.md>) | Quick Select bands, the VISUAL gate and scorer bans |
| [Interactive Mode knowledge](<../../../claude project/knowledge/Prompt Improver - Interactive Mode.md>) | Question triggers, `Image` route and interaction limits |
| [DEPTH knowledge](<../../../claude project/knowledge/Prompt Improver - DEPTH Thinking Framework.md>) | Energy levels and complexity assessment |
| [Image Mode knowledge](<../../../claude project/knowledge/Prompt Improver - Image Mode.md>) | FRAME workflow, VISUAL image rubric and platform negatives |
| [Image Mode Library knowledge](<../../../claude project/knowledge/Prompt Improver - Assets - Image Mode Library.md>) | Image platform syntax and FRAME banks |
| [Format Guide Markdown knowledge](<../../../claude project/knowledge/Prompt Improver - Format Guide Markdown.md>) | Markdown header, complexity labels and format lock |

---

## 5. SOURCE METADATA

- Group: Project framework coverage
- Playbook ID: PFW-020
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-framework-coverage/frame-medium-library-science-poster-canvas.md`
