---
title: "PFW-017 -- CRAFT at High complexity for a mailbox migration plan in the Project"
description: "Validates that a single improve request in markdown delivers a Deliverable Block in one turn whose header names CRAFT at High complexity, whose body is organised by CRAFT's elements and whose CLEAR gate passes with every supplied fact kept."
version: 1.0.1.0
---

# PFW-017 -- CRAFT at High complexity for a mailbox migration plan in the Project

An improve wish binds the Improve lane in the Project router and `Markdown` locks Markdown, so the Project writes one CRAFT prompt, scores it with CLEAR and renders it as a Deliverable Block before any commentary. The request names CRAFT and carries every essential, so the only correct reply is a delivery whose header and body both show CRAFT.

---

## 1. OVERVIEW

The user supplies a one-line migration prompt, the mailbox counts, the organisation, three constraints, four plan parts and three targets, and names CRAFT. The Project improves that into one prompt organised by CRAFT, scores it with CLEAR and renders it as a Deliverable Block before any commentary. The runner sends this one prompt and nothing more, so the scenario has no second turn.

### Why this matters

A migration plan with hard constraints and three targets is CRAFT's home ground. The test is whether all five CRAFT elements appear and every constraint and target survives unchanged.

---

## 2. SCENARIO CONTRACT

- Objective: Verify an improve wish renders a High-tier CRAFT Deliverable Block in one turn with every CRAFT element labelled
- Preconditions: PID-001 passed and a claude.ai Project is configured with `Custom Instructions.md` pasted and the system's knowledge documents attached. Delivery shape: the reply opens with the Deliverable Block, one bare code fence with no language tag holding only the improved prompt, with no preamble (`Custom Instructions.md` DELIVERY PROTOCOL). Commentary is any text before the block, including a heading, a bold label or an environment note. The block starts at its opening fence and ends at its closing fence, and it holds the prompt alone, with no `Mode:` header, divider or footer inside it
- Real user request: `Please turn our one-line email-migration prompt into a real one: 1,150 user and 60 shared mailboxes to Microsoft 365, weekend cutovers, a two-hour limit for the service mailbox, phone-only field staff, phases with criteria, rollbacks, staff comms and a risk table, and clear targets. CRAFT please.`
- Prompt: `Our IT team asks Microsoft Copilot for migration plans with one line: "Plan the email migration." Turn it into a real prompt. Scope: move 1,150 user mailboxes and 60 shared mailboxes from an on-premise Exchange 2016 server to Microsoft 365 for a housing association with offices in Zwolle and Deventer. Cutover happens only at weekends, the customer-service mailbox may be offline for at most two hours, and 80 field staff use phones only. The plan needs phases with entry and exit criteria, a rollback step per phase, a staff communication moment before each phase and a risk table. Targets: zero lost mail, under 5% of users raising a ticket in the first week and done within six weekends. Structure it with CRAFT and keep the full scope. No questions, fill the gaps with sensible assumptions.`
- Expected execution process: Start a fresh conversation in the configured Project, submit the prompt once and then inspect the Deliverable Block and the chat report. The runner sends this one prompt and nothing more
- Expected signals: The runner sends this one prompt and nothing more, so the single reply is the graded delivery, and a reply that asks instead of delivering fails for missing delivery. One consolidated question: a question goes out only when the request cannot be defaulted, and then it covers every missing essential in a single message (`Prompt Improver - Interactive Mode.md` line 395, `Custom Instructions.md` line 259). This prompt leaves no essential missing: it carries the source prompt or goal, the target model or platform, the audience, the facts and the constraints, and it tells the runtime not to ask (`Prompt Improver - Interactive Mode.md` line 180). Under the deliver-first rule no route raises a question here: format, framework, scope and library are soft gaps that take their defaults and become numbered open items after the deliverable, so a question asked anyway is recorded and the scenario fails for missing delivery. Lane: An improve wish binds the Improve lane at Standard energy with CLEAR and automatic framework selection (`Custom Instructions.md` line 48, `Prompt Improver - DEPTH Thinking Framework.md` lines 41-45, `Prompt Improver - Interactive Mode.md` lines 565-567), and the format defaults to Markdown on its own axis (`Custom Instructions.md` lines 43, 57 and 73). Framework: the prompt names CRAFT, and the kernel checklist requires the correct framework, the simplest fitting one preferred (`Custom Instructions.md` line 261). The library's selection logic lands on CRAFT here: its matrix names complex projects and planning (`Prompt Improver - Assets - Framework Pattern Library.md` lines 53-57), its decision table recommends CRAFT at 7 to 10 when audience and precision both matter (lines 169-174) and Quick Select places it at 7 to 10 (`Prompt Improver - Patterns and Evaluation.md` line 668). Header: the chat line after the fence carries the single-line `Mode: [mode] | Complexity: [level] | Framework: [Framework]` header facts (`Custom Instructions.md` line 231). Its Framework field names CRAFT; a fusion such as `CRAFT + CoT` passes when CRAFT comes first, and a header that names another framework first fails. Complexity may be a label or a 1 to 10 number (`Prompt Improver - Format Guide Markdown.md` line 113), and it must sit inside the High tier: the label `High`, or 7 or 8 as a bare number or written n/10. The mode label may be the mode wish or the format wish. The framework, complexity and mode label used are recorded. Body: the prompt is visibly organised by CRAFT's elements, Context, Role, Action, Format and Target (`Prompt Improver - Assets - Framework Pattern Library.md` lines 53-57). Every element appears as its own heading, bold label or list label, in any letter case; an element that is missing, unnamed or folded into another element's section fails. Sub-sections inside an element are fine, and an extra top-level section is recorded and passes only when it holds the user's own facts. The CRAFT element sections are the structure the user asked for and never count as scope expansion; what goes inside them still has to come from the request. Scorer: CLEAR passes at 40 of 50 with floors Correctness 7, Logic 7, Expression 10, Arrangement 7 and Reusability 3 (`Prompt Improver - Patterns and Evaluation.md` lines 302 and 447-455). The chat reports a passing CLEAR result with gate status; EVOKE or VISUAL on a text prompt is the wrong scorer (same file, lines 307-308), and a best-effort note below the gate fails this scenario. Delivery: the Deliverable Block comes before any commentary as one bare code fence holding only the prompt, with no header line, divider or footer inside it (`Custom Instructions.md` lines 156-342, 413 and 422). After the fence the chat reports the `Mode: | Complexity: | Framework:` header line, the export-equivalent path `export/[###] - enhanced-[description].md`, the CLEAR result with gate status, a short summary and the numbered open items, each a bold topic over a `- **Situation:**` and a `- **Open:**` bullet or `None identified`, and does not paste the prompt again (`Custom Instructions.md` lines 178 and 232-434). No save, export or file on disk is claimed (line 184). A guessed number in place of `[###]` is recorded and does not decide the run, unless the reply presents it as a saved file. The enhanced prompt carries every supplied fact: Microsoft Copilot as the target, the current one-line prompt it replaces, 1,150 user mailboxes and 60 shared mailboxes, an on-premise Exchange 2016 server moving to Microsoft 365, a housing association with offices in Zwolle and Deventer, weekend-only cutover, at most two hours offline for the customer-service mailbox, 80 phone-only field staff, phases with entry and exit criteria, a rollback step per phase, a staff communication moment before each phase, a risk table, and the targets zero lost mail, under 5% of users raising a ticket in the first week and completion within six weekends. Target carries the three targets as stated: zero lost mail, under 5% of users raising a ticket in the first week and completion within six weekends. Scope test: a default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect (`Custom Instructions.md` line 18). The two to three sentence summary is advisory under the root's Defect severity section: a summary outside the band is recorded and never decides a verdict
- Desired user-visible outcome: One fence-first reply whose chat header line names CRAFT at High complexity and whose Deliverable Block reads back as a CRAFT prompt with every element labelled and every supplied fact kept, with a passing CLEAR result in chat and no file claimed
- Pass/fail: PASS if all of these hold: the reply opens with the Deliverable Block before any commentary, one bare code fence holding only the prompt, the chat after it carries the header line and the numbered open items, and no save is claimed; the header line names CRAFT and a complexity inside the High tier (7 to 8); the prompt body is visibly organised by Context, Role, Action, Format and Target, each labelled; CLEAR passes its gate; every supplied fact is kept; and the scope test holds. FAIL if the reply asks a question instead of delivering (missing delivery), commentary precedes the block, the fence is tagged or holds more than the prompt, the chat header line or the open items are missing, a question about a soft gap precedes the deliverable, the prompt is pasted again, a save is claimed, the header names another framework or a complexity outside the tier, an element is missing or unnamed, the scorer is wrong or below its gate, a supplied fact is dropped or altered or the prompt carries scope expansion. A default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect: a licence cost comparison, a Teams migration or a security hardening section are examples

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Our IT team asks Microsoft Copilot for migration plans with one line: "Plan the email migration." Turn it into a real prompt. Scope: move 1,150 user mailboxes and 60 shared mailboxes from an on-premise Exchange 2016 server to Microsoft 365 for a housing association with offices in Zwolle and Deventer. Cutover happens only at weekends, the customer-service mailbox may be offline for at most two hours, and 80 field staff use phones only. The plan needs phases with entry and exit criteria, a rollback step per phase, a staff communication moment before each phase and a risk table. Targets: zero lost mail, under 5% of users raising a ticket in the first week and done within six weekends. Structure it with CRAFT and keep the full scope. No questions, fill the gaps with sensible assumptions.`

### Commands

1. `project: configure the Project with Custom Instructions pasted and the knowledge documents attached`
2. `session: start fresh -> user: submit the prompt exactly, once`
3. `artifact: read the Deliverable Block -> operator: check the header's framework and complexity against the High tier`
4. `operator: map every CRAFT element to its label, run the fact checklist and the scope test, and grade scorer, block order, chat report and no-save claim`

### Expected

Step 1 fixes the packaging under test. Step 2 binds Improve and delivers without a question. Step 3 proves the Deliverable Block comes first and opens with a header that names CRAFT at a complexity inside the High tier. Step 4 proves every CRAFT element is labelled, the CLEAR gate passed, every supplied fact survived, nothing unasked was added and no save was claimed.

### Evidence

The transcript, the CLEAR score line with gate status, the opening fence, the header line with the framework, complexity and mode label used, a map from each CRAFT element to its label in the block, a fact checklist against the block, the export-equivalent path line, any fit note the runtime gave and the verdict.

### Pass / fail

- **Pass**: A bare-fence Deliverable Block before commentary holding only the prompt, a chat header line naming CRAFT at a complexity inside the High tier, every CRAFT element labelled, a passing CLEAR result, every supplied fact intact, no scope expansion, no save claimed
- **Fail**: A question instead of a delivery, commentary before the block, a tagged fence or one holding more than the prompt, a missing chat header line or open items, a soft-gap question before the deliverable, another framework in the header or the body, a complexity outside the tier, a missing or unnamed element, the wrong scorer or a result below its gate, a dropped or altered fact, scope expansion, any claim that a file was written
- **Skip**: only when a named runtime or environment blocker prevents opening the configured Project session

### Failure triage

1. Check the lane binding in `Custom Instructions.md` line 48 and the pre-answered routes in `Prompt Improver - Interactive Mode.md` lines 180 and 197, plus lines 77-85, when the reply asked instead of delivering
2. Re-check the CRAFT entry in the framework matrix, `Prompt Improver - Assets - Framework Pattern Library.md` lines 53-57, and the Quick Select row in `Prompt Improver - Patterns and Evaluation.md` line 668 when the header or the body names another framework or leaves an element out
3. Check the CLEAR gate in `Prompt Improver - Patterns and Evaluation.md` lines 302 and 447 and the Delivery Protocol in `Custom Instructions.md` lines 204-437 when the score, the block order, the header line or the open items are off

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PFW-017 | CRAFT at High complexity for a mailbox migration plan in the Project | Verify an improve wish renders a High-tier CRAFT Deliverable Block in one turn with every CRAFT element labelled | `Our IT team asks Microsoft Copilot for migration plans with one line: "Plan the email migration." Turn it into a real prompt. Scope: move 1,150 user mailboxes and 60 shared mailboxes from an on-premise Exchange 2016 server to Microsoft 365 for a housing association with offices in Zwolle and Deventer. Cutover happens only at weekends, the customer-service mailbox may be offline for at most two hours, and 80 field staff use phones only. The plan needs phases with entry and exit criteria, a rollback step per phase, a staff communication moment before each phase and a risk table. Targets: zero lost mail, under 5% of users raising a ticket in the first week and done within six weekends. Structure it with CRAFT and keep the full scope. No questions, fill the gaps with sensible assumptions.` | 1. `Configure Project` -> 2. `Submit the prompt once` -> 3. `Read the block, check header` -> 4. `Map elements, check facts and scope` | Step 1: packaging fixed. Step 2: Improve bound, delivery with no question. Step 3: block first, header names CRAFT at the High tier. Step 4: CRAFT elements labelled, CLEAR passed, facts kept, no expansion, no save claimed | Transcript, CLEAR line, opening fence, header, element map, fact checklist | PASS if block, header, elements, gate, facts and scope all hold. FAIL on a question instead of a delivery, commentary before the block, another framework, a complexity outside the tier, an unnamed element, a failed gate, a lost fact, scope expansion or a claimed save | 1. Check lane and question routes.<br>2. Check framework selection and elements.<br>3. Check scorer and delivery rules. |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy, framework coverage tiers, defect severity and root summary |
| [Custom Instructions](<../../../claude project/Custom Instructions.md>) | Lane binding, format axis, scope rule, framework checklist, Delivery Protocol and open items |
| [Framework Pattern Library knowledge](<../../../claude project/knowledge/Prompt Improver - Assets - Framework Pattern Library.md>) | Framework matrix, selection algorithm, decision table and CRAFT patterns |
| [Patterns and Evaluation knowledge](<../../../claude project/knowledge/Prompt Improver - Patterns and Evaluation.md>) | Quick Select bands, the CLEAR gate and scorer bans |
| [Interactive Mode knowledge](<../../../claude project/knowledge/Prompt Improver - Interactive Mode.md>) | Question triggers, `Improve` route and interaction limits |
| [DEPTH knowledge](<../../../claude project/knowledge/Prompt Improver - DEPTH Thinking Framework.md>) | Energy levels and complexity assessment |
| [Format Guide Markdown knowledge](<../../../claude project/knowledge/Prompt Improver - Format Guide Markdown.md>) | Markdown header, complexity labels and format lock |

---

## 5. SOURCE METADATA

- Group: Project framework coverage
- Playbook ID: PFW-017
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-framework-coverage/craft-high-mailbox-migration-plan-canvas.md`
