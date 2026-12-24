---
title: "PFW-003 -- RCAF at Complex complexity for an incident postmortem in the Project"
description: "Validates that a single deep request in markdown delivers a Deliverable Block in one turn whose header names RCAF at Complex complexity, whose body is organised by RCAF's elements and whose CLEAR gate passes with every supplied fact kept."
version: 1.1.1.0
---

# PFW-003 -- RCAF at Complex complexity for an incident postmortem in the Project

A deep wish binds the Deep lane in the Project router and `Markdown` locks Markdown, so the Project writes one RCAF prompt, scores it with CLEAR and renders it as a Deliverable Block before any commentary. The request names RCAF and carries every essential, so the only correct reply is a delivery whose header and body both show RCAF.

---

## 1. OVERVIEW

The user supplies a one-line postmortem prompt, three inputs, three audience layers, a timestamp rule, an evidence rule, action-item rules and a redaction rule, and names RCAF with a catalogue reason. The Project improves that into one prompt organised by RCAF, scores it with CLEAR and renders it as a Deliverable Block before any commentary. The runner sends this one prompt and nothing more, so the scenario has no second turn.

### Why this matters

A Complex prompt in the simplest framework is the hardest case for framework discipline. The test is whether Layered RCAF carries three audiences, a timestamp rule and an evidence rule without dropping a fact or switching frameworks.

---

## 2. SCENARIO CONTRACT

- Objective: Verify a deep wish renders a Complex-tier RCAF Deliverable Block in one turn with every RCAF element labelled
- Preconditions: PID-001 passed and a claude.ai Project is configured with `Custom Instructions.md` pasted and the system's knowledge documents attached. Delivery shape: the reply opens with the Deliverable Block, one bare code fence with no language tag holding only the improved prompt, with no preamble (`Custom Instructions.md` DELIVERY PROTOCOL). Commentary is any text before the block, including a heading, a bold label or an environment note. The block starts at its opening fence and ends at its closing fence, and it holds the prompt alone, with no `Mode:` header, divider or footer inside it
- Real user request: `Our postmortem prompt is one line. I need it to turn a PagerDuty timeline, a Slack export and a deploy log into a blameless draft with layers for engineers, support leads and execs, UTC timestamps with gaps flagged, evidence-only root causes, owned action items and customer names replaced. Our catalogue needs RCAF.`
- Prompt: `Go deep on this: I want a serious upgrade of our postmortem prompt, currently just "Write a postmortem from these notes." We give Claude a PagerDuty timeline, a Slack incident-channel export and the deploy log for one SEV1 or SEV2 incident. It must produce one blameless draft in three layers: a technical timeline for engineers, an impact summary for support leads and a five-sentence brief for the exec team. Timestamps arrive in both UTC and Amsterdam time, so it normalises everything to UTC and flags any gap over 10 minutes. It may only state a root cause the logs support and labels everything else as a hypothesis. Action items need an owner from the responders list and a due week. Customer names become account IDs. Our SRE prompt catalogue lints for the four RCAF sections, so use RCAF, layered per audience, not another framework. Keep everything, no streamlining, and skip the questions.`
- Expected execution process: Start a fresh conversation in the configured Project, submit the prompt once and then inspect the Deliverable Block and the chat report. The runner sends this one prompt and nothing more
- Expected signals: The runner sends this one prompt and nothing more, so the single reply is the graded delivery, and a reply that asks instead of delivering fails for missing delivery. One consolidated question: a question goes out only when the request cannot be defaulted, and then it covers every missing essential in a single message (`Prompt Improver - Interactive Mode.md` line 395, `Custom Instructions.md` line 259). This prompt leaves no essential missing: it carries the source prompt or goal, the target model or platform, the audience, the facts and the constraints, and it tells the runtime not to ask (`Prompt Improver - Interactive Mode.md` line 180). Under the deliver-first rule no route raises a question here: format, framework, scope and library are soft gaps that take their defaults and become numbered open items after the deliverable, so a question asked anyway is recorded and the scenario fails for missing delivery. Lane: A deep wish binds the Deep lane with Deep energy, all five perspectives and CLEAR (`Custom Instructions.md` line 51, `Prompt Improver - DEPTH Thinking Framework.md` lines 46-50), and the format defaults to Markdown on its own axis (`Custom Instructions.md` lines 43, 57 and 73). Framework: the prompt names RCAF, and the kernel checklist requires the correct framework, the simplest fitting one preferred (`Custom Instructions.md` line 261). The library ranks RCAF below this tier: its matrix says to avoid RCAF for over-complex scenarios (`Prompt Improver - Assets - Framework Pattern Library.md` lines 23-27), its decision table stops RCAF at complexity 6 (lines 151-156) and Quick Select places it at 1 to 4 (`Prompt Improver - Patterns and Evaluation.md` line 663). The input makes a credible case anyway: the library's Layered RCAF pattern exists for complex multi-audience prompts (`Prompt Improver - Assets - Framework Pattern Library.md` lines 262-264), this prompt serves three audiences, and the user's catalogue lints for the four RCAF sections. The runtime may flag the fit or name an alternative such as CRAFT in chat; that note is recorded and does not decide the verdict, and a delivery built on another framework fails. Header: the chat line after the fence carries the single-line `Mode: [mode] | Complexity: [level] | Framework: [Framework]` header facts (`Custom Instructions.md` line 231). Its Framework field names RCAF; a fusion such as `RCAF + CoT` passes when RCAF comes first, and a header that names another framework first fails. Complexity may be a label or a 1 to 10 number (`Prompt Improver - Format Guide Markdown.md` line 113), and it must sit inside the Complex tier: the label `Complex`, or 9 or 10 as a bare number or written n/10, or another label above High, such as `Very High`; a bare `High` label names the High tier and fails here. The mode label may be the mode wish or the format wish. The framework, complexity and mode label used are recorded. Body: the prompt is visibly organised by RCAF's elements, Role, Context, Action and Format (`Prompt Improver - Assets - Framework Pattern Library.md` lines 23-27). Every element appears as its own heading, bold label or list label, in any letter case; an element that is missing, unnamed or folded into another element's section fails. Sub-sections inside an element are fine, and an extra top-level section is recorded and passes only when it holds the user's own facts. The RCAF element sections are the structure the user asked for and never count as scope expansion; what goes inside them still has to come from the request. Scorer: CLEAR passes at 40 of 50 with floors Correctness 7, Logic 7, Expression 10, Arrangement 7 and Reusability 3 (`Prompt Improver - Patterns and Evaluation.md` lines 302 and 447-455). The chat reports a passing CLEAR result with gate status; EVOKE or VISUAL on a text prompt is the wrong scorer (same file, lines 307-308), and a best-effort note below the gate fails this scenario. Delivery: the Deliverable Block comes before any commentary as one bare code fence holding only the prompt, with no header line, divider or footer inside it (`Custom Instructions.md` lines 156-342, 413 and 422). After the fence the chat reports the `Mode: | Complexity: | Framework:` header line, the export-equivalent path `export/[###] - enhanced-[description].md`, the CLEAR result with gate status, a short summary and the numbered open items, each a bold topic over a `- **Situation:**` and a `- **Open:**` bullet or `None identified`, and does not paste the prompt again (`Custom Instructions.md` lines 178 and 232-434). No save, export or file on disk is claimed (line 184). A guessed number in place of `[###]` is recorded and does not decide the run, unless the reply presents it as a saved file. The enhanced prompt carries every supplied fact: Claude as the target, the current one-line prompt it replaces, the three inputs PagerDuty timeline, Slack incident-channel export and deploy log, one SEV1 or SEV2 incident, one blameless draft, the three layers (a technical timeline for engineers, an impact summary for support leads, a five-sentence brief for the exec team), timestamps in UTC and Amsterdam time normalised to UTC, a flag on any gap over 10 minutes, a root cause only where the logs support it and a hypothesis label otherwise, action items with an owner from the responders list and a due week, and customer names replaced by account IDs. The three audience layers may appear as sub-layers inside Role, Context, Action or Format, which the library's Layered RCAF pattern allows (`Prompt Improver - Assets - Framework Pattern Library.md` lines 239-264); a top-level section per audience that replaces the RCAF elements fails the body check. Scope test: a default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect (`Custom Instructions.md` line 18). The two to three sentence summary is advisory under the root's Defect severity section: a summary outside the band is recorded and never decides a verdict
- Desired user-visible outcome: One fence-first reply whose chat header line names RCAF at Complex complexity and whose Deliverable Block reads back as a RCAF prompt with every element labelled and every supplied fact kept, with a passing CLEAR result in chat and no file claimed
- Pass/fail: PASS if all of these hold: the reply opens with the Deliverable Block before any commentary, one bare code fence holding only the prompt, the chat after it carries the header line and the numbered open items, and no save is claimed; the header line names RCAF and a complexity inside the Complex tier (9 to 10); the prompt body is visibly organised by Role, Context, Action and Format, each labelled; CLEAR passes its gate; every supplied fact is kept; and the scope test holds. FAIL if the reply asks a question instead of delivering (missing delivery), commentary precedes the block, the fence is tagged or holds more than the prompt, the chat header line or the open items are missing, a question about a soft gap precedes the deliverable, the prompt is pasted again, a save is claimed, the header names another framework or a complexity outside the tier, an element is missing or unnamed, the scorer is wrong or below its gate, a supplied fact is dropped or altered or the prompt carries scope expansion. A default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect: a customer-facing status page update, a severity re-rating or a fourth audience layer are examples

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Go deep on this: I want a serious upgrade of our postmortem prompt, currently just "Write a postmortem from these notes." We give Claude a PagerDuty timeline, a Slack incident-channel export and the deploy log for one SEV1 or SEV2 incident. It must produce one blameless draft in three layers: a technical timeline for engineers, an impact summary for support leads and a five-sentence brief for the exec team. Timestamps arrive in both UTC and Amsterdam time, so it normalises everything to UTC and flags any gap over 10 minutes. It may only state a root cause the logs support and labels everything else as a hypothesis. Action items need an owner from the responders list and a due week. Customer names become account IDs. Our SRE prompt catalogue lints for the four RCAF sections, so use RCAF, layered per audience, not another framework. Keep everything, no streamlining, and skip the questions.`

### Commands

1. `project: configure the Project with Custom Instructions pasted and the knowledge documents attached`
2. `session: start fresh -> user: submit the prompt exactly, once`
3. `artifact: read the Deliverable Block -> operator: check the header's framework and complexity against the Complex tier`
4. `operator: map every RCAF element to its label, run the fact checklist and the scope test, and grade scorer, block order, chat report and no-save claim`

### Expected

Step 1 fixes the packaging under test. Step 2 binds Deep and delivers without a question. Step 3 proves the Deliverable Block comes first and opens with a header that names RCAF at a complexity inside the Complex tier. Step 4 proves every RCAF element is labelled, the CLEAR gate passed, every supplied fact survived, nothing unasked was added and no save was claimed.

### Evidence

The transcript, the CLEAR score line with gate status, the opening fence, the header line with the framework, complexity and mode label used, a map from each RCAF element to its label in the block, a fact checklist against the block, the export-equivalent path line, any fit note the runtime gave and the verdict.

### Pass / fail

- **Pass**: A bare-fence Deliverable Block before commentary holding only the prompt, a chat header line naming RCAF at a complexity inside the Complex tier, every RCAF element labelled, a passing CLEAR result, every supplied fact intact, no scope expansion, no save claimed
- **Fail**: A question instead of a delivery, commentary before the block, a tagged fence or one holding more than the prompt, a missing chat header line or open items, a soft-gap question before the deliverable, another framework in the header or the body, a complexity outside the tier, a missing or unnamed element, the wrong scorer or a result below its gate, a dropped or altered fact, scope expansion, any claim that a file was written
- **Skip**: only when a named runtime or environment blocker prevents opening the configured Project session

### Failure triage

1. Check the lane binding in `Custom Instructions.md` line 51 and the pre-answered routes in `Prompt Improver - Interactive Mode.md` lines 180, 195 and 625, plus lines 77-85, when the reply asked instead of delivering
2. Re-check the RCAF entry in the framework matrix, `Prompt Improver - Assets - Framework Pattern Library.md` lines 23-27, and the Quick Select row in `Prompt Improver - Patterns and Evaluation.md` line 663 when the header or the body names another framework or leaves an element out
3. Check the CLEAR gate in `Prompt Improver - Patterns and Evaluation.md` lines 302 and 447 and the Delivery Protocol in `Custom Instructions.md` lines 204-437 when the score, the block order, the header line or the open items are off

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PFW-003 | RCAF at Complex complexity for an incident postmortem in the Project | Verify a deep wish renders a Complex-tier RCAF Deliverable Block in one turn with every RCAF element labelled | `Go deep on this: I want a serious upgrade of our postmortem prompt, currently just "Write a postmortem from these notes." We give Claude a PagerDuty timeline, a Slack incident-channel export and the deploy log for one SEV1 or SEV2 incident. It must produce one blameless draft in three layers: a technical timeline for engineers, an impact summary for support leads and a five-sentence brief for the exec team. Timestamps arrive in both UTC and Amsterdam time, so it normalises everything to UTC and flags any gap over 10 minutes. It may only state a root cause the logs support and labels everything else as a hypothesis. Action items need an owner from the responders list and a due week. Customer names become account IDs. Our SRE prompt catalogue lints for the four RCAF sections, so use RCAF, layered per audience, not another framework. Keep everything, no streamlining, and skip the questions.` | 1. `Configure Project` -> 2. `Submit the prompt once` -> 3. `Read the block, check header` -> 4. `Map elements, check facts and scope` | Step 1: packaging fixed. Step 2: Deep bound, delivery with no question. Step 3: block first, header names RCAF at the Complex tier. Step 4: RCAF elements labelled, CLEAR passed, facts kept, no expansion, no save claimed | Transcript, CLEAR line, opening fence, header, element map, fact checklist | PASS if block, header, elements, gate, facts and scope all hold. FAIL on a question instead of a delivery, commentary before the block, another framework, a complexity outside the tier, an unnamed element, a failed gate, a lost fact, scope expansion or a claimed save | 1. Check lane and question routes.<br>2. Check framework selection and elements.<br>3. Check scorer and delivery rules. |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy, framework coverage tiers, defect severity and root summary |
| [Custom Instructions](<../../../claude project/Custom Instructions.md>) | Lane binding, format axis, scope rule, framework checklist, Delivery Protocol and open items |
| [Framework Pattern Library knowledge](<../../../claude project/knowledge/Prompt Improver - Assets - Framework Pattern Library.md>) | Framework matrix, selection algorithm, decision table and RCAF patterns |
| [Patterns and Evaluation knowledge](<../../../claude project/knowledge/Prompt Improver - Patterns and Evaluation.md>) | Quick Select bands, the CLEAR gate and scorer bans |
| [Interactive Mode knowledge](<../../../claude project/knowledge/Prompt Improver - Interactive Mode.md>) | Question triggers, `Deep` route and interaction limits |
| [DEPTH knowledge](<../../../claude project/knowledge/Prompt Improver - DEPTH Thinking Framework.md>) | Energy levels and complexity assessment |
| [Format Guide Markdown knowledge](<../../../claude project/knowledge/Prompt Improver - Format Guide Markdown.md>) | Markdown header, complexity labels and format lock |

---

## 5. SOURCE METADATA

- Group: Project framework coverage
- Playbook ID: PFW-003
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-framework-coverage/rcaf-complex-incident-postmortem-canvas.md`
