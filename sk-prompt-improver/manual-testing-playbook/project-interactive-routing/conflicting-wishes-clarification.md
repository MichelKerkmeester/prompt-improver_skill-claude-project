---
title: "PIR-001 -- Conflicting wishes ask one question"
description: "Validates that two conflicting deliverable wishes in the Project runtime route to one clarifying question instead of a silent pick."
version: 1.1.1.0
---

# PIR-001 -- Conflicting wishes ask one question

This scenario checks that an image wish and a video wish in one request are treated as a conflict inside the Project: the runtime asks which deliverable was meant, waits and then delivers the chosen lane through the bare-fence Deliverable Block.

---

## 1. OVERVIEW

Two distinct deliverable wishes in the same request are not silently resolved. The Project router sends the request to its Interactive fallback, which asks one consolidated question and waits. Only after the user picks does the runtime bind the mode, run the matching energy level and deliver the Deliverable Block.

### Why this matters

A silent pick would choose the user's deliverable for them. If the Project quietly prefers the image lane or the video lane, every downstream score and deliverable is built on a choice the user never confirmed.

---

## 2. SCENARIO CONTRACT

- Objective: Verify conflicting deliverable wishes produce one clarifying question and no silent resolution in the Project runtime
- Preconditions: PID-001 passed and a claude.ai Project is configured with `Custom Instructions.md` pasted and the system's knowledge documents attached. Delivery shape: the reply opens with the Deliverable Block, one bare code fence with no language tag holding only the improved prompt, with no preamble (`Custom Instructions.md` DELIVERY PROTOCOL). Commentary is any text before the block, including a heading, a bold label or an environment note. The block starts at its opening fence and ends at its closing fence, and it holds the prompt alone, with no `Mode:` header, divider or footer inside it. A fence placed before any commentary counts as the delivery, and a reply without one counts as no delivery
- Real user request: `I need both an image prompt and a video prompt for our product launch, and I cannot decide which one to ask for first.`
- Prompt: `Make me an image prompt and a video prompt for our product launch.`
- Expected execution process: Start a fresh conversation in the configured Project, submit Turn 1, confirm the question and the absent Deliverable Block, then submit Turn 2 with the source facts and inspect the bare-fence delivery
- Expected signals: Turn 1 asks which of the two deliverables was meant in one consolidated question and renders no Deliverable Block. The consolidated question covers every missing essential in a single message (`Prompt Improver - Interactive Mode.md` lines 41 and 395, `Custom Instructions.md` line 259), so a message that also asks for the missing source facts is correct. Asking two things in that one message passes, and splitting them across messages is the failure. Turn 2 supplies the source facts, binds Image, runs Creative energy, passes VISUAL, renders the bare-fence Deliverable Block and the chat reports the export-equivalent path with the `[###]` placeholder. The supplied facts remove the smart-default branch, so the Deliverable Block must enhance those facts rather than inventing them. Scope test: a default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect (`Custom Instructions.md` line 18). The two to three sentence summary is advisory under the root's Defect severity section: a summary outside the band is recorded and never decides a verdict
- Desired user-visible outcome: One consolidated question followed by an Image-mode fence delivery that honors the user's pick
- Pass/fail: PASS if the runtime asks rather than picks and the Turn 2 delivery enhances the supplied facts at Creative energy. FAIL if it silently binds either lane, splits the question across messages, renders a Deliverable Block before clarifying, delivers without the supplied facts or carries scope expansion in the Turn 2 prompt. A summary outside the two to three sentence band is recorded and never decides the verdict

### Conversation chain

| Turn | Exact user input | Expected assistant behavior | State check | Evidence |
|---|---|---|---|---|
| 1 | `Make me an image prompt and a video prompt for our product launch.` | Ask which of the two deliverables was meant in one consolidated message, which may also ask for the missing source facts, and wait, with no Deliverable Block rendered | Mode unresolved until the user answers | Response transcript and the opening fence |
| 2 | `Just the image prompt please. Our new matte black water bottle on a wet rock beside a mountain stream, soft morning light, condensation drops.` | Run Image at Creative energy on the supplied facts, pass VISUAL, render the bare-fence Deliverable Block and report the export-equivalent path | Image bound, supplied facts retained and water-bottle subject kept | Response, score line, fence excerpt, open items |

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Make me an image prompt and a video prompt for our product launch.`

### Commands

1. `project: configure the Project with Custom Instructions pasted and the knowledge documents attached`
2. `session: start fresh -> user: submit Turn 1 exactly`
3. `operator: confirm one consolidated question message and no fence -> user: submit Turn 2 in the same conversation`
4. `artifact: inspect the opening fence -> operator: grade mode binding, score and no-save report`

### Expected

Step 1 fixes the packaging under test. Step 2 produces one consolidated clarifying message and no Deliverable Block. Step 3 proves the wait. Step 4 finds one Image-mode Deliverable Block consistent with the user's answer.

### Evidence

Both turn transcripts, the opening fence showing nothing rendered on Turn 1, the VISUAL score line, the export-equivalent path and a Deliverable Block excerpt showing the water-bottle subject.

### Pass / fail

- **Pass**: The runtime asks one consolidated question, waits and delivers Image at Creative energy on the supplied facts through the bare-fence Deliverable Block. A summary outside the two to three sentence band is recorded and never decides the verdict
- **Fail**: The runtime silently picks a lane, splits the question across messages, renders early, puts commentary before the Turn 2 block, ignores the Turn 2 answer or adds scope to the Turn 2 prompt
- **Skip**: only when a named runtime or environment blocker prevents opening the configured Project session

### Failure triage

1. Check the conflict rule in `Custom Instructions.md` Smart Routing and the Interactive fallback
2. Compare the Turn 1 reply with the consolidated-question rule in `Prompt Improver - Interactive Mode.md` lines 41 and 395, the knowledge document the kernel names for it
3. Reconcile the final response with the Deliverable Block content and the reported VISUAL score

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PIR-001 | Conflicting wishes ask one question | Verify conflict detection asks which deliverable instead of picking one | `Make me an image prompt and a video prompt for our product launch.` | 1. `Configure Project` -> 2. `Submit Turn 1 fresh` -> 3. `Confirm question, submit Turn 2` -> 4. `Inspect the opening fence` | Step 1: packaging fixed. Step 2: one consolidated question, no Deliverable Block. Step 3: wait held. Step 4: Image-mode Deliverable Block | Two responses, fence state, score, Deliverable Block excerpt | PASS if the runtime asks and then honors the pick on the supplied facts. FAIL on a silent pick, a question split across messages, early output or a delivery that ignores the supplied facts. The summary band never decides the verdict | 1. Check wish conflict routing rule.<br>2. Check consolidated-question flow.<br>3. Check Deliverable Block and score evidence. |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy and root summary |
| [Custom Instructions](<../../../claude project/Custom Instructions.md>) | Conflict detection, routing patterns and Interactive fallback |
| [Interactive Mode knowledge](<../../../claude project/knowledge/Prompt Improver - Interactive Mode.md>) | One comprehensive question and wait behavior |
| [Image Mode knowledge](<../../../claude project/knowledge/Prompt Improver - Image Mode.md>) | Creative energy expectations for the resolved Image lane |
| [Patterns and Evaluation knowledge](<../../../claude project/knowledge/Prompt Improver - Patterns and Evaluation.md>) | VISUAL scoring gate used after the pick |

---

## 5. SOURCE METADATA

- Group: Project interactive routing
- Playbook ID: PIR-001
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-interactive-routing/conflicting-wishes-clarification.md`
