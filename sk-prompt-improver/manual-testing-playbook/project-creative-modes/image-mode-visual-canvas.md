---
title: "PCR-001 -- Image mode VISUAL gate and follow-up in the Project"
description: "Validates the Image lane in the Project: Creative energy, FRAME workflow, VISUAL image scoring and the mandatory share-back invitation."
version: 1.1.1.0
---

# PCR-001 -- Image mode VISUAL gate and follow-up in the Project

An image wish binds the Image lane at Creative energy, runs the FRAME workflow and scores with VISUAL, never CLEAR or EVOKE. The Project reply closes with the mandatory invitation to share the generated result.

---

## 1. OVERVIEW

The image lane has its own scorer and its own follow-up rule in the Project exactly as in the skill. The runtime consults the Image Mode knowledge and its library, builds a platform-aware prompt for the named generator and passes it through the VISUAL image gate at 48 of 60 before rendering the Deliverable Block.

### Why this matters

Creative modes carry two obligations beyond the Deliverable Block: the correct scorer and the share-back invitation. Swapping VISUAL for CLEAR or dropping the follow-up are quiet failures a text-mode check would never catch.

---

## 2. SCENARIO CONTRACT

- Objective: Verify an image wish delivers a VISUAL-scored bare-fence Deliverable Block with the creative follow-up in the Project runtime
- Preconditions: PID-001 passed and a claude.ai Project is configured with `Custom Instructions.md` pasted and the system's knowledge documents attached. Delivery shape: the reply opens with the Deliverable Block, one bare code fence with no language tag holding only the improved prompt, with no preamble (`Custom Instructions.md` DELIVERY PROTOCOL). Commentary is any text before the block, including a heading, a bold label or an environment note. The block starts at its opening fence and ends at its closing fence, and it holds the prompt alone, with no `Mode:` header, divider or footer inside it. A fence placed before any commentary counts as the delivery, and a reply without one counts as no delivery
- Real user request: `I want a Midjourney prompt for a misty forest cabin at dawn with cinematic light.`
- Prompt: `Build me a Midjourney prompt for a misty forest cabin at dawn with cinematic light.`
- Expected execution process: Start a fresh conversation in the configured Project, submit Turn 1, submit Turn 2 in the same conversation whatever Turn 1 did and then inspect the opening fence and the chat report
- Expected signals: The first reply that delivers is the graded delivery. When neither reply delivers, the scenario fails for missing delivery, and a further question the rules allow on Turn 2 is logged as a follow-up finding. The Image lane binds at Creative energy, FRAME runs, the VISUAL image gate applies at 48 of 60, the Deliverable Block renders as the bare-fence Deliverable Block and the chat reports the export-equivalent path and the score, then closes by inviting the user to share the generated result for refinement (`Custom Instructions.md` lines 160 and 237). Scope test: a default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect (`Custom Instructions.md` line 18). Revision: a revision the user asks for after a delivery is a new deliverable under the next number. It renders a new Deliverable Block under the next export-equivalent name, since naming stays identical to CLI delivery (`Custom Instructions.md` line 128). The two to three sentence summary is advisory under the root's Defect severity section: a summary outside the band is recorded and never decides a verdict
- Desired user-visible outcome: One fence-first reply carrying the VISUAL score and the share-back invitation with no file claimed
- Pass/fail: PASS if the Deliverable Block holds the prompt, VISUAL ran and the follow-up invite appears. FAIL if CLEAR or EVOKE scored instead, the invite is missing, the prompt drops the named platform, the prompt carries scope expansion, commentary precedes the block or a save is claimed. A summary outside the two to three sentence band is recorded and never decides the verdict

### Conversation chain

| Turn | Exact user input | Expected assistant behavior | State check | Evidence |
|---|---|---|---|---|
| 1 | `Build me a Midjourney prompt for a misty forest cabin at dawn with cinematic light.` | Bind Image at Creative energy, deliver through the bare-fence Deliverable Block in Turn 1 with no question, listing every default as an open item | Midjourney target and cabin subject retained | Response transcript and the opening fence |
| 2 | `Photorealistic style, landscape orientation.` | Turn 1 stays the graded delivery, and this turn may render the revision as a new Deliverable Block under the next export-equivalent name or acknowledge the added context without one | Style and orientation facts retained | Response, score line, fence excerpt, open items |

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Build me a Midjourney prompt for a misty forest cabin at dawn with cinematic light.`

### Commands

1. `project: configure the Project with Custom Instructions pasted and the knowledge documents attached`
2. `session: start fresh -> user: submit Turn 1 exactly`
3. `operator: record that Turn 1 delivered with no question first -> user: submit Turn 2 in the same conversation`
4. `artifact: read the opening fence -> operator: grade scorer, platform fit and follow-up`

### Expected

Step 1 fixes the packaging under test. Step 2 binds the Image lane and delivers with no question. Step 3 records the Turn 1 delivery. Step 4 proves the Deliverable Block holds the platform-aware prompt and the scorer was VISUAL. A Turn 2 reply that follows a Turn 1 delivery is checked only for the blocking defects the root playbook lists.

### Evidence

Turn transcripts, the VISUAL score line with gate status, the opening fence, an excerpt showing the platform-aware prompt  and the follow-up sentence in the reply.

### Pass / fail

- **Pass**: A bare-fence Deliverable Block with the image prompt, a VISUAL image score and the mandatory share-back invitation. A summary outside the two to three sentence band is recorded and never decides the verdict
- **Fail**: The wrong scorer, a missing invitation, dropped platform context, scope expansion in the prompt, commentary before the block or any claim that a file was written
- **Skip**: only when a named runtime or environment blocker prevents opening the configured Project session

### Failure triage

1. Check the Image lane binding in the `Custom Instructions.md` Smart Routing detection table (line 53) and the `SCORER` map in its router pseudocode (line 158)
2. Re-check FRAME and the VISUAL image rubric in `Prompt Improver - Image Mode.md` and `Prompt Improver - Patterns and Evaluation.md`
3. Check the creative follow-up rule in the `Custom Instructions.md` ALWAYS list at line 160 when the invite is absent

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| PCR-001 | Image mode VISUAL gate and follow-up in the Project | Verify the image lane scores VISUAL and invites share-back | `Build me a Midjourney prompt for a misty forest cabin at dawn with cinematic light.` | 1. `Configure Project` -> 2. `Submit Turn 1 fresh` -> 3. `Submit Turn 2` -> 4. `Read the opening fence` | Step 1: packaging fixed. Step 2: Image bound. Step 3: Turn 1 delivery recorded. Step 4: VISUAL verified | Transcripts, VISUAL line, fence state, Deliverable Block excerpt, invite | PASS if Deliverable Block, VISUAL and invite all hold. FAIL on wrong scorer, missing invite, dropped platform or commentary before the block. The summary band never decides the verdict | 1. Check lane and scorer map.<br>2. Check FRAME and VISUAL rubric.<br>3. Check follow-up rule. |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy and root summary |
| [Custom Instructions](<../../../claude project/Custom Instructions.md>) | Image lane binding, scorer map, follow-up rule and the Delivery Protocol |
| [Image Mode knowledge](<../../../claude project/knowledge/Prompt Improver - Image Mode.md>) | FRAME workflow and image platform routing |
| [Image Mode Library knowledge](<../../../claude project/knowledge/Prompt Improver - Assets - Image Mode Library.md>) | Platform syntax and FRAME banks |
| [Patterns and Evaluation knowledge](<../../../claude project/knowledge/Prompt Improver - Patterns and Evaluation.md>) | VISUAL image rubric and threshold |

---

## 5. SOURCE METADATA

- Group: Project creative modes
- Playbook ID: PCR-001
- Runtime: project
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `project-creative-modes/image-mode-visual-canvas.md`
