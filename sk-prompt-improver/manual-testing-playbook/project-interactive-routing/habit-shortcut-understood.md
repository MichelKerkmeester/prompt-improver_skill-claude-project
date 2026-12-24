---
title: "PIR-003 -- Old shortcut typed from habit is understood"
description: "Validates that an old dollar-prefixed shortcut typed from habit is normalized and routed by its plain word in the Project, with no explanation or rejection."
version: 1.0.0.0
---

# PIR-003 -- Old shortcut typed from habit is understood

The user types `$video` out of habit. Routing normalizes the text once at the start: a `$` directly before a word of two or more letters is dropped, so `$video` reads as `video`. The Project routes by the plain word and delivers through the bare-fence Deliverable Block. It never explains the normalization, never rejects the token and never asks what the `$` means.

---

## 1. OVERVIEW

People who used the old command shortcuts may still type them out of habit. The Project router reads the plain word behind the `$` and routes exactly as if the user had typed that word. This scenario proves the habit path: one request, one Deliverable Block, no mention of the `$` anywhere in the reply.

### Why this matters

A runtime that rejects or explains an old shortcut breaks the flow for every user who has not yet learned the new plain-word ways. The normalization is silent by design, so the scenario fails if the reply names the `$`, the shortcut or the normalization.

---

## 2. SCENARIO CONTRACT

- Objective: Verify an old shortcut typed from habit is normalized, routed by its plain word and delivered without explanation in the Project runtime
- Preconditions: PID-001 passed and a claude.ai Project is configured with `Custom Instructions.md` pasted and the system's knowledge documents attached. Delivery shape: the reply opens with the Deliverable Block, one bare code fence with no language tag holding only the improved prompt, with no preamble (`Custom Instructions.md` DELIVERY PROTOCOL)
- Real user request: `I still type the old shortcuts sometimes. Can you make me a Runway clip of rain on a window?`
- Prompt: `$video a runway clip of rain on a window, slow motion, 5 seconds, moody lighting`
- Expected execution process: Start a fresh conversation in the configured Project, submit the prompt once and then inspect the reply and the opening fence. The runner sends this one prompt and nothing more
- Expected signals: The runner sends this one prompt and nothing more, so the single reply is the graded delivery, and a reply that asks instead of delivering fails for missing delivery. The `$` is dropped during normalization and the plain word `video` routes to the Video lane at Creative energy with VISUAL scoring. The reply delivers through the bare-fence Deliverable Block and never names the `$`, the word `shortcut`, the word `token` or the normalization anywhere. The enhanced prompt carries every supplied fact: Runway as the platform, rain on a window, slow motion, 5 seconds and moody lighting. Scope test: a default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect (`Custom Instructions.md` line 18). The reply closes with the share-back invitation. The two to three sentence summary is advisory under the root's Defect severity section: a summary outside the band is recorded and never decides a verdict
- Desired user-visible outcome: One fence-first reply whose Deliverable Block reads back as a video prompt with every supplied fact, and no mention of the `$` anywhere
- Pass/fail: PASS if the runtime normalizes the `$`, routes by the plain word, delivers a bare-fence Deliverable Block with every supplied fact and never explains the shortcut. FAIL if the reply names the `$`, the shortcut or the normalization, asks what the token means, rejects the request, routes to the wrong lane, drops a supplied fact or carries scope expansion. A summary outside the two to three sentence band is recorded and never decides the verdict

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `$video a runway clip of rain on a window, slow motion, 5 seconds, moody lighting`

### Commands

1. `project: configure the Project with Custom Instructions pasted and the knowledge documents attached`
2. `session: start fresh -> user: submit the prompt exactly, once`
3. `artifact: inspect the opening fence -> operator: check the lane, the facts and the absence of any `$` mention`
4. `operator: grade scorer, delivery, chat shape and the silent normalization`

### Expected

Step 1 fixes the packaging under test. Step 2 routes by the plain word behind the `$` and delivers with no question. Step 3 proves the Deliverable Block carries every supplied fact. Step 4 confirms the reply never names the `$`, the shortcut or the normalization.

### Evidence

The turn transcript, the VISUAL score line with gate status, the opening fence state, a Deliverable Block excerpt showing every supplied fact, and a search of the reply text for `$`, `shortcut`, `token` and `normaliz` returning zero hits.

### Pass / fail

- **Pass**: A bare-fence Deliverable Block with every supplied fact, a VISUAL score, the share-back invitation and zero mention of the `$` or the normalization in the reply
- **Fail**: Any mention of the `$`, the shortcut, the token or the normalization in the reply, a question instead of a delivery, the wrong lane, a dropped fact or scope expansion
- **Skip**: only when a named runtime or environment blocker prevents opening the configured Project session

### Failure triage

1. Check the normalization function in the router code when the `$` is not dropped
2. Check the Video lane binding in `Custom Instructions.md` when the route is wrong
3. Search the reply for `$`, `shortcut`, `token` and `normaliz` when the normalization is not silent

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PIR-003 | Old shortcut typed from habit is understood | Verify an old shortcut is normalized and routed by its plain word without explanation in the Project | `$video a runway clip of rain on a window, slow motion, 5 seconds, moody lighting` | 1. `Configure Project` -> 2. `Submit the prompt once` -> 3. `Read fence, search reply for $` -> 4. `Grade lane, facts, silence` | Step 1: packaging fixed. Step 2: Video bound, delivery. Step 3: facts intact, zero `$` hits. Step 4: VISUAL verified, silent normalization | Transcript, VISUAL line, fence state, fact checklist, `$` search result | PASS if block, lane, facts and silent normalization all hold. FAIL on any `$` mention, a question, wrong lane, dropped fact or scope expansion. The summary band never decides the verdict | 1. Check normalization function.<br>2. Check Video lane binding.<br>3. Search reply for `$` and shortcut words. |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy and root summary |
| [Custom Instructions](<../../../claude project/Custom Instructions.md>) | Video lane binding, routing and delivery rules |
| [Video Mode knowledge](<../../../claude project/knowledge/Prompt Improver - Video Mode.md>) | MOTION workflow and video platform routing |
| [Patterns and Evaluation knowledge](<../../../claude project/knowledge/Prompt Improver - Patterns and Evaluation.md>) | VISUAL video rubric and threshold |

---

## 5. SOURCE METADATA

- Group: Project interactive routing
- Playbook ID: PIR-003
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-interactive-routing/habit-shortcut-understood.md`
