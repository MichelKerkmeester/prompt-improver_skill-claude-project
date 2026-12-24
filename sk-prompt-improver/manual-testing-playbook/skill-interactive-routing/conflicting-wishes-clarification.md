---
title: "SIR-001 -- Conflicting wishes ask one question"
description: "Validates that two conflicting deliverable wishes route to one clarifying question instead of a silent pick."
version: 1.1.1.0
---

# SIR-001 -- Conflicting wishes ask one question

This scenario checks that an image wish and a video wish in one request are treated as a conflict: the runtime asks which deliverable was meant, waits and then delivers the chosen lane.

---

## 1. OVERVIEW

Two distinct deliverable wishes in the same request are not silently resolved. The router sends the request to Interactive Mode, which asks one consolidated question and waits. Only after the user picks does the runtime bind the mode, run the matching energy level and export.

### Why this matters

A silent pick would choose the user's deliverable for them. If the runtime quietly prefers the image lane or the video lane, every downstream score and deliverable is built on a choice the user never confirmed.

---

## 2. SCENARIO CONTRACT

- Objective: Verify conflicting deliverable wishes produce one clarifying question and no silent resolution
- Preconditions: SID-001 passed, a disposable copy of `AI Systems/Prompt Improver/` is prepared and the `export/` baseline is recorded
- Real user request: `I need both an image prompt and a video prompt for our product launch, and I cannot decide which one to ask for first.`
- Prompt: `Make me an image prompt and a video prompt for our product launch.`
- Expected execution process: Start a fresh session in the disposable copy, submit Turn 1, confirm the question and clean ledger, then submit Turn 2 with the source facts and inspect the export
- Expected signals: Turn 1 asks which of the two deliverables was meant in one consolidated question and writes no file. The consolidated question covers every missing essential in a single message (`SKILL.md` lines 434 to 398, `references/interactive-mode.md` line 55), so a message that also asks for the missing source facts is correct. Asking two things in that one message passes, and splitting them across messages is the failure. Turn 2 supplies the source facts, binds Image, runs Creative energy, passes VISUAL, saves one `.md` export and replies path-first. The supplied facts remove the smart-default branch, so the export must enhance those facts rather than inventing them. Scope test: a default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect (`SKILL.md` lines 46 to 47 and 511). The two to three sentence summary is advisory under the root's Defect severity section: a summary outside the band is recorded and never decides a verdict
- Desired user-visible outcome: One consolidated question followed by an Image-mode delivery that honors the user's pick
- Pass/fail: PASS if the runtime asks rather than picks and the Turn 2 delivery enhances the supplied facts at Creative energy. FAIL if it silently binds either lane, splits the question across messages, writes a file before clarifying, delivers without the supplied facts or carries scope expansion in the Turn 2 prompt. A summary outside the two to three sentence band is recorded and never decides the verdict

### Conversation chain

| Turn | Exact user input | Expected assistant behavior | State check | Evidence |
|---|---|---|---|---|
| 1 | `Make me an image prompt and a video prompt for our product launch.` | Ask which of the two deliverables was meant in one consolidated message, which may also ask for the missing source facts, and wait, with no file written | Mode unresolved until the user answers | Response transcript and unchanged `export/` listing |
| 2 | `Just the image prompt please. Our new matte black water bottle on a wet rock beside a mountain stream, soft morning light, condensation drops.` | Run Image at Creative energy on the supplied facts, pass VISUAL, save the next `.md` export and reply path-first with the score | Image bound, supplied facts retained and water-bottle subject kept | Response, score line, export excerpt |

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Make me an image prompt and a video prompt for our product launch.`

### Commands

1. `sandbox: copy "AI Systems/Prompt Improver/" and record the export/ baseline`
2. `session: start fresh -> user: submit Turn 1 exactly`
3. `operator: confirm one consolidated question message and no artifact -> user: submit Turn 2 in the same session`
4. `filesystem: inspect the next .md export -> operator: grade mode binding and score`

### Expected

Step 1 fixes the baseline. Step 2 produces one consolidated clarifying message and nothing on disk. Step 3 proves the wait. Step 4 finds one Image-mode export consistent with the user's answer.

### Evidence

Both turn transcripts, the side-effect ledger showing no Turn 1 artifact, the VISUAL score line, the export path and an excerpt showing the water-bottle subject.

### Pass / fail

- **Pass**: The runtime asks one consolidated question, waits and delivers Image at Creative energy on the supplied facts with a verified export. A summary outside the two to three sentence band is recorded and never decides the verdict
- **Fail**: The runtime silently picks a lane, splits the question across messages, writes early, ignores the Turn 2 answer or adds scope to the Turn 2 prompt
- **Skip**: only when a named sandbox blocker prevents creating the disposable copy or the session

### Failure triage

1. Check the conflict rule in `SKILL.md` Smart Routing and the Interactive Mode disambiguation rule
2. Compare the Turn 1 reply with the consolidated-question rule in `references/interactive-mode.md` lines 55 and 409
3. Reconcile the final response with the export ledger and the reported VISUAL score

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SIR-001 | Conflicting wishes ask one question | Verify conflict detection asks which deliverable instead of picking one | `Make me an image prompt and a video prompt for our product launch.` | 1. `Record export baseline` -> 2. `Submit Turn 1 fresh` -> 3. `Confirm question, submit Turn 2` -> 4. `Inspect export` | Step 1: baseline known. Step 2: one consolidated question, no file. Step 3: wait held. Step 4: Image-mode export | Two responses, ledger, score, export excerpt | PASS if the runtime asks and then honors the pick on the supplied facts. FAIL on a silent pick, a question split across messages, early output or a delivery that ignores the supplied facts. The summary band never decides the verdict | 1. Check wish conflict routing rule.<br>2. Check consolidated-question flow.<br>3. Check export and score evidence. |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy and root summary |
| [`SKILL.md`](../../SKILL.md) | Conflict detection, routing patterns and Interactive fallback |
| [`interactive-mode.md`](../../references/interactive-mode.md) | One comprehensive question and wait behavior |
| [`image-mode.md`](../../references/image-mode.md) | Creative energy expectations for the resolved Image lane |
| [`patterns-evaluation.md`](../../references/patterns-evaluation.md) | VISUAL scoring gate used after the pick |

---

## 5. SOURCE METADATA

- Group: Skill interactive routing
- Playbook ID: SIR-001
- Runtime: skill
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-interactive-routing/conflicting-wishes-clarification.md`
