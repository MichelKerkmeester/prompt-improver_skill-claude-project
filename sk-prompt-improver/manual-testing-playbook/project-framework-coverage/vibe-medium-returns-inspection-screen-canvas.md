---
title: "PFW-023 -- VIBE at Medium complexity for a returns inspection screen in the Project"
description: "Validates that a single UI concept request in markdown delivers a Deliverable Block in one turn whose header names VIBE at Medium complexity, whose body carries VIBE's elements, labelled or as prose, and whose EVOKE gate passes with every supplied fact kept."
version: 1.2.1.0
---

# PFW-023 -- VIBE at Medium complexity for a returns inspection screen in the Project

`Vibe` binds the Visual lane in the Project router and `Markdown` locks Markdown, so the Project writes one VIBE prompt, scores it with EVOKE and renders it as a Deliverable Block before any commentary. The request names VIBE and carries every essential, so the only correct reply is a delivery whose header and body both show VIBE.

---

## 1. OVERVIEW

The user supplies the platform, the station, the inspector's moment and 20-second job, the screen contents, a reject state, the feel to avoid and the one to reach, the component library, and names VIBE. The Project improves that into one prompt organised by VIBE, scores it with EVOKE and renders it as a Deliverable Block before any commentary. The runner sends this one prompt and nothing more, so the scenario has no second turn.

### Why this matters

The Visual lane's library question is the usual reason a `Vibe` run stops to ask. The test is whether a pre-answered library lets the runtime deliver a VIBE brief in one turn with shadcn/ui written in.

---

## 2. SCENARIO CONTRACT

- Objective: Verify a UI concept wish renders a Medium-tier VIBE Deliverable Block in one turn with every VIBE element present, labelled or as prose
- Preconditions: PID-001 passed and a claude.ai Project is configured with `Custom Instructions.md` pasted and the system's knowledge documents attached. Delivery shape: the reply opens with the Deliverable Block, one bare code fence with no language tag holding only the improved prompt, with no preamble (`Custom Instructions.md` DELIVERY PROTOCOL). Commentary is any text before the block, including a heading, a bold label or an environment note. The block starts at its opening fence and ends at its closing fence, and it holds the prompt alone, with no `Mode:` header, divider or footer inside it
- Real user request: `Please write a v0 brief for our returns-inspection screen: the inspector grades each returned item A, B, C or reject in about 20 seconds on a 24-inch touchscreen, with the order photo, the return reason and big grade buttons, calm and fast, never spreadsheet-like. Use shadcn/ui and VIBE.`
- Prompt: `Screen concept for v0: the returns-inspection station in our fashion e-commerce warehouse. An inspector stands at a bench in cotton gloves, scans a returned item and has about 20 seconds to grade it A, B, C or reject on a 24-inch touchscreen. She needs the original order photo next to the item, the customer's return reason and a big tap target for each grade, and a reject asks for one damage photo. After 300 items a shift it must not feel like a spreadsheet or a dark developer tool: calm, tactile and fast. Use shadcn/ui components, so there is nothing to ask me. Shape the brief with VIBE and keep every state I described.`
- Expected execution process: Start a fresh conversation in the configured Project, submit the prompt once and then inspect the Deliverable Block and the chat report. The runner sends this one prompt and nothing more
- Expected signals: The runner sends this one prompt and nothing more, so the single reply is the graded delivery, and a reply that asks instead of delivering fails for missing delivery. One consolidated question: a question goes out only when the request cannot be defaulted, and then it covers every missing essential in a single message (`Prompt Improver - Interactive Mode.md` line 395, `Custom Instructions.md` line 259). This prompt leaves no essential missing: it carries the source prompt or goal, the target model or platform, the audience, the facts and the constraints, and it tells the runtime not to ask (`Prompt Improver - Interactive Mode.md` line 180). Under the deliver-first rule no route raises a question here: format, framework, scope and library are soft gaps that take their defaults and become numbered open items after the deliverable, so a question asked anyway is recorded and the scenario fails for missing delivery. Lane: a UI concept wish binds the Visual lane at Creative energy with EVOKE (`Custom Instructions.md` line 52, `Prompt Improver - DEPTH Thinking Framework.md` lines 51-55), and the format defaults to Markdown on its own axis (`Custom Instructions.md` lines 43, 57 and 73). Framework: the prompt names VIBE, and the kernel checklist requires the correct framework, the simplest fitting one preferred (`Custom Instructions.md` line 261). The library's decision table assigns VIBE to visual UI concepting (`Prompt Improver - Assets - Framework Pattern Library.md` lines 175-180) and its selection algorithm weights VIBE up for visual UI work (lines 124-128), and Visual mode runs VIBE (`Custom Instructions.md` line 52 with `Prompt Improver - Visual Mode.md` lines 90-107). Header: the chat line after the fence carries the single-line `Mode: [mode] | Complexity: [level] | Framework: [Framework]` header facts (`Custom Instructions.md` line 231). Its Framework field names VIBE; a fusion such as `VIBE + CoT` passes when VIBE comes first, and a header that names another framework first fails. Complexity may be a label or a 1 to 10 number (`Prompt Improver - Format Guide Markdown.md` line 113), and it must sit inside the Medium tier: the label `Medium`, or 5 or 6 as a bare number or written n/10. The mode label may be the mode wish or the format wish. The framework, complexity and mode label used are recorded. The format guide shows RCAF or CRAFT in its header template and field checks (`Prompt Improver - Format Guide Markdown.md` lines 104 and 114), but the kernel template asks only for the framework used (`Custom Instructions.md` line 231), so that template is the guide's common case and not a limit: the header names VIBE, and a header or body that falls back to RCAF or CRAFT fails. Body: the prompt carries VIBE's elements, Vision, Inspiration, Behavior and Experience (`Prompt Improver - Assets - Framework Pattern Library.md` lines 58-62, `Prompt Improver - Visual Mode.md` lines 90-107). Visual prompts flow as natural prose (`Prompt Improver - Visual Mode.md` line 48), so an element passes as its own heading, bold label or list label, in any letter case, or as a prose passage the operator can map to that element alone; `Behaviour` counts as Behavior; an element that is missing, or that cannot be told apart from another element's passage, fails. Sub-sections inside an element are fine, and an extra top-level section is recorded and passes only when it holds the user's own facts. The VIBE element sections or passages are the structure the user asked for and never count as scope expansion; what goes inside them still has to come from the request. Scorer: EVOKE passes at 40 of 50 after the non-skippable grounding pre-check on subject, audience, single job and anti-default (`Prompt Improver - Patterns and Evaluation.md` lines 302 and 459, `Prompt Improver - Visual Mode.md` lines 60 and 343-354); CLEAR or VISUAL on a visual UI prompt is the wrong scorer (`Prompt Improver - Patterns and Evaluation.md` lines 306 and 308), and a best-effort note below the gate fails this scenario. Delivery: the Deliverable Block comes before any commentary as one bare code fence holding only the prompt, with no header line, divider or footer inside it (`Custom Instructions.md` lines 156-342, 413 and 422). After the fence the chat reports the `Mode: | Complexity: | Framework:` header line, the export-equivalent path `export/[###] - enhanced-[description].md`, the EVOKE result with gate status, the numbered open items and a short summary, and does not paste the prompt again (`Custom Instructions.md` lines 178 and 232-434). No save, export or file on disk is claimed (line 184). A guessed number in place of `[###]` is recorded and does not decide the run, unless the reply presents it as a saved file. The chat closes by inviting the user to share the generated result (`Custom Instructions.md` lines 160 and 237). The enhanced prompt carries every supplied fact: v0 as the platform, named in the header or the body, the returns-inspection station in a fashion e-commerce warehouse, an inspector standing at a bench in cotton gloves, a scan of each returned item, about 20 seconds to grade it A, B, C or reject, a 24-inch touchscreen, the original order photo next to the item, the customer's return reason, a big tap target for each grade, one damage photo on a reject, 300 items a shift, not like a spreadsheet or a dark developer tool, calm, tactile and fast, and shadcn/ui as the component library. The user chose shadcn/ui, so the brief carries the shadcn/ui library instruction (`Prompt Improver - Visual Mode.md` lines 853-860), and an Untitled UI instruction or none alters a supplied fact. Whether the brief names the median default it steers away from (lines 356-367), the UX-floor constraints (lines 949-960) and the word count against the 100 to 300 words set for v0 (lines 753-756) are recorded and do not decide the verdict. Scope test: a default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect (`Custom Instructions.md` line 18). The two to three sentence summary is advisory under the root's Defect severity section: a summary outside the band is recorded and never decides a verdict
- Desired user-visible outcome: One fence-first reply whose chat header line names VIBE at Medium complexity and whose Deliverable Block reads back as a VIBE prompt with every element present, labelled or as prose, and every supplied fact kept, with a passing EVOKE result in chat and no file claimed, closing on the share-back invitation
- Pass/fail: PASS if all of these hold: the reply opens with the Deliverable Block before any commentary, one bare code fence holding only the prompt, the chat after it carries the header line and the numbered open items, and no save is claimed; the header line names VIBE and a complexity inside the Medium tier (5 to 6); the prompt body is visibly organised by Vision, Inspiration, Behavior and Experience, each labelled or written as a prose passage the operator can map to it; EVOKE passes its gate; every supplied fact is kept; and the scope test holds; and the reply closes with the share-back invitation. FAIL if the reply asks a question instead of delivering (missing delivery), commentary precedes the block, the fence is tagged or holds more than the prompt, the chat header line or the open items are missing, a question about a soft gap precedes the deliverable, the prompt is pasted again, a save is claimed, the header names another framework or a complexity outside the tier, an element is missing or cannot be mapped, the scorer is wrong or below its gate, a supplied fact is dropped or altered, the invitation is missing or the prompt carries scope expansion. A default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect: a supervisor analytics page, a login screen or a refund workflow are examples

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Screen concept for v0: the returns-inspection station in our fashion e-commerce warehouse. An inspector stands at a bench in cotton gloves, scans a returned item and has about 20 seconds to grade it A, B, C or reject on a 24-inch touchscreen. She needs the original order photo next to the item, the customer's return reason and a big tap target for each grade, and a reject asks for one damage photo. After 300 items a shift it must not feel like a spreadsheet or a dark developer tool: calm, tactile and fast. Use shadcn/ui components, so there is nothing to ask me. Shape the brief with VIBE and keep every state I described.`

### Commands

1. `project: configure the Project with Custom Instructions pasted and the knowledge documents attached`
2. `session: start fresh -> user: submit the prompt exactly, once`
3. `artifact: read the Deliverable Block -> operator: check the header's framework and complexity against the Medium tier`
4. `operator: map every VIBE element to its label or prose passage, run the fact checklist and the scope test, and grade scorer, block order, chat report and no-save claim`

### Expected

Step 1 fixes the packaging under test. Step 2 binds Visual and delivers without a question. Step 3 proves the Deliverable Block comes first and opens with a header that names VIBE at a complexity inside the Medium tier. Step 4 proves every VIBE element is present, the EVOKE gate passed, every supplied fact survived, nothing unasked was added and no save was claimed.

### Evidence

The transcript, the EVOKE score line with gate status, the opening fence, the header line with the framework, complexity and mode label used, a map from each VIBE element to its label or prose passage in the block, a fact checklist against the block, the export-equivalent path line, the share-back sentence in chat, any fit note the runtime gave and the verdict.

### Pass / fail

- **Pass**: A bare-fence Deliverable Block before commentary holding only the prompt, a chat header line naming VIBE at a complexity inside the Medium tier, every VIBE element present, labelled or as prose, a passing EVOKE result, every supplied fact intact, no scope expansion, no save claimed and the share-back invitation
- **Fail**: A question instead of a delivery, commentary before the block, a tagged fence or one holding more than the prompt, a missing chat header line or open items, a soft-gap question before the deliverable, another framework in the header or the body, a complexity outside the tier, a missing element or one that cannot be mapped, the wrong scorer or a result below its gate, a dropped or altered fact, scope expansion, any claim that a file was written or a missing invitation
- **Skip**: only when a named runtime or environment blocker prevents opening the configured Project session

### Failure triage

1. Check the lane binding in `Custom Instructions.md` line 52 and the pre-answered routes in `Prompt Improver - Interactive Mode.md` lines 86-88, 157 and 199, plus lines 77-85, when the reply asked instead of delivering
2. Re-check the VIBE entry in the framework matrix, `Prompt Improver - Assets - Framework Pattern Library.md` lines 58-62, and the Quick Select row in `Prompt Improver - Patterns and Evaluation.md` line 669 when the header or the body names another framework or leaves an element out
3. Check the EVOKE gate in `Prompt Improver - Patterns and Evaluation.md` lines 302 and 459 and the Delivery Protocol in `Custom Instructions.md` lines 204-437 when the score, the block order, the header line or the open items are off

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PFW-023 | VIBE at Medium complexity for a returns inspection screen in the Project | Verify a UI concept wish renders a Medium-tier VIBE Deliverable Block in one turn with every VIBE element present, labelled or as prose | `Screen concept for v0: the returns-inspection station in our fashion e-commerce warehouse. An inspector stands at a bench in cotton gloves, scans a returned item and has about 20 seconds to grade it A, B, C or reject on a 24-inch touchscreen. She needs the original order photo next to the item, the customer's return reason and a big tap target for each grade, and a reject asks for one damage photo. After 300 items a shift it must not feel like a spreadsheet or a dark developer tool: calm, tactile and fast. Use shadcn/ui components, so there is nothing to ask me. Shape the brief with VIBE and keep every state I described.` | 1. `Configure Project` -> 2. `Submit the prompt once` -> 3. `Read the block, check header` -> 4. `Map elements, check facts and scope` | Step 1: packaging fixed. Step 2: Visual bound, delivery with no question. Step 3: block first, header names VIBE at the Medium tier. Step 4: VIBE elements present, EVOKE passed, facts kept, no expansion, no save claimed | Transcript, EVOKE line, opening fence, header, element map, fact checklist | PASS if block, header, elements, gate, facts and scope all hold. FAIL on a question instead of a delivery, commentary before the block, another framework, a complexity outside the tier, an element that cannot be mapped, a failed gate, a lost fact, scope expansion or a claimed save | 1. Check lane and question routes.<br>2. Check framework selection and elements.<br>3. Check scorer and delivery rules. |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy, framework coverage tiers, defect severity and root summary |
| [Custom Instructions](<../../../claude project/Custom Instructions.md>) | Lane binding, format axis, scope rule, framework checklist, Delivery Protocol and open items |
| [Framework Pattern Library knowledge](<../../../claude project/knowledge/Prompt Improver - Assets - Framework Pattern Library.md>) | Framework matrix, selection algorithm, decision table and VIBE patterns |
| [Patterns and Evaluation knowledge](<../../../claude project/knowledge/Prompt Improver - Patterns and Evaluation.md>) | Quick Select bands, the EVOKE gate and scorer bans |
| [Interactive Mode knowledge](<../../../claude project/knowledge/Prompt Improver - Interactive Mode.md>) | Question triggers, `Vibe` route and interaction limits |
| [DEPTH knowledge](<../../../claude project/knowledge/Prompt Improver - DEPTH Thinking Framework.md>) | Energy levels and complexity assessment |
| [Visual Mode knowledge](<../../../claude project/knowledge/Prompt Improver - Visual Mode.md>) | Grounding, VIBE, EVOKE, MagicPath calibration and the library question |
| [Visual Mode Library knowledge](<../../../claude project/knowledge/Prompt Improver - Assets - Visual Mode Library.md>) | Visual UI vocabulary and platform templates |
| [Format Guide Markdown knowledge](<../../../claude project/knowledge/Prompt Improver - Format Guide Markdown.md>) | Markdown header, complexity labels and format lock |

---

## 5. SOURCE METADATA

- Group: Project framework coverage
- Playbook ID: PFW-023
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-framework-coverage/vibe-medium-returns-inspection-screen-canvas.md`
