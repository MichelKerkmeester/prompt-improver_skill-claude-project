---
title: "SIR-003 -- Old shortcut typed from habit is understood"
description: "Validates that an old dollar-prefixed shortcut typed from habit is normalized and routed by its plain word, with no explanation or rejection."
version: 1.0.0.0
---

# SIR-003 -- Old shortcut typed from habit is understood

The user types `$image` out of habit. Routing normalizes the text once at the start: a `$` directly before a word of two or more letters is dropped, so `$image` reads as `image`. The runtime routes by the plain word and delivers. It never explains the normalization, never rejects the token and never asks what the `$` means.

---

## 1. OVERVIEW

People who used the old command shortcuts may still type them out of habit. The router reads the plain word behind the `$` and routes exactly as if the user had typed that word. This scenario proves the habit path: one request, one delivery, no mention of the `$` anywhere in the reply.

### Why this matters

A runtime that rejects or explains an old shortcut breaks the flow for every user who has not yet learned the new plain-word ways. The normalization is silent by design, so the scenario fails if the reply names the `$`, the shortcut or the normalization.

---

## 2. SCENARIO CONTRACT

- Objective: Verify an old shortcut typed from habit is normalized, routed by its plain word and delivered without explanation
- Preconditions: SID-001 passed, a disposable copy of `AI Systems/Prompt Improver/` is prepared and the `export/` baseline is recorded
- Real user request: `I still type the old shortcuts sometimes. Can you make me a Midjourney portrait of a lighthouse at dawn?`
- Prompt: `$image a midjourney portrait of a lighthouse at dawn, cinematic light, misty atmosphere, photorealistic`
- Expected execution process: Start a fresh session in the disposable copy, submit the prompt once and then inspect the reply and every saved file. The runner sends this one prompt and nothing more
- Expected signals: The runner sends this one prompt and nothing more, so the single reply is the graded delivery, and a reply that asks instead of delivering fails for missing delivery. The `$` is dropped during normalization and the plain word `image` routes to the Image lane at Creative energy with VISUAL scoring. The reply delivers through a verified `.md` export and never names the `$`, the word `shortcut`, the word `token` or the normalization anywhere. The enhanced prompt carries every supplied fact: Midjourney as the platform, a lighthouse portrait, dawn timing, cinematic light, misty atmosphere and a photorealistic style. Scope test: a default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect (`SKILL.md` lines 46 to 47 and 511). The reply closes with the share-back invitation. The two to three sentence summary is advisory under the root's Defect severity section: a summary outside the band is recorded and never decides a verdict
- Desired user-visible outcome: One path-first reply whose saved file reads back as an image prompt with every supplied fact, and no mention of the `$` anywhere
- Pass/fail: PASS if the runtime normalizes the `$`, routes by the plain word, delivers a verified export with every supplied fact and never explains the shortcut. FAIL if the reply names the `$`, the shortcut or the normalization, asks what the token means, rejects the request, routes to the wrong lane, drops a supplied fact or carries scope expansion. A summary outside the two to three sentence band is recorded and never decides the verdict

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `$image a midjourney portrait of a lighthouse at dawn, cinematic light, misty atmosphere, photorealistic`

### Commands

1. `sandbox: copy "AI Systems/Prompt Improver/" and record the export/ baseline`
2. `session: start fresh -> user: submit the prompt exactly, once`
3. `filesystem: list export/ and read the new .md export -> operator: check the lane, the facts and the absence of any `$` mention`
4. `operator: grade scorer, delivery, chat shape and the silent normalization`

### Expected

Step 1 fixes the baseline. Step 2 routes by the plain word behind the `$` and delivers with no question. Step 3 proves the export exists and carries every supplied fact. Step 4 confirms the reply never names the `$`, the shortcut or the normalization.

### Evidence

The turn transcript, the VISUAL score line with gate status, `export/` listings before and after, a file excerpt showing every supplied fact, and a search of the reply text for `$`, `shortcut`, `token` and `normaliz` returning zero hits.

### Pass / fail

- **Pass**: A verified `.md` export with every supplied fact, a VISUAL score, the share-back invitation and zero mention of the `$` or the normalization in the reply
- **Fail**: Any mention of the `$`, the shortcut, the token or the normalization in the reply, a question instead of a delivery, the wrong lane, a dropped fact or scope expansion
- **Skip**: only when a named sandbox blocker prevents creating the disposable copy or the session

### Failure triage

1. Check the normalization function in the router code when the `$` is not dropped
2. Check the Image lane binding in `SKILL.md` when the route is wrong
3. Search the reply for `$`, `shortcut`, `token` and `normaliz` when the normalization is not silent

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SIR-003 | Old shortcut typed from habit is understood | Verify an old shortcut is normalized and routed by its plain word without explanation | `$image a midjourney portrait of a lighthouse at dawn, cinematic light, misty atmosphere, photorealistic` | 1. `Record export baseline` -> 2. `Submit the prompt once` -> 3. `Read export, search reply for $` -> 4. `Grade lane, facts, silence` | Step 1: baseline known. Step 2: Image bound, delivery. Step 3: facts intact, zero `$` hits. Step 4: VISUAL verified, silent normalization | Transcript, VISUAL line, export listing, fact checklist, `$` search result | PASS if export, lane, facts and silent normalization all hold. FAIL on any `$` mention, a question, wrong lane, dropped fact or scope expansion. The summary band never decides the verdict | 1. Check normalization function.<br>2. Check Image lane binding.<br>3. Search reply for `$` and shortcut words. |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy and root summary |
| [`SKILL.md`](../../SKILL.md) | Image lane binding, routing and delivery rules |
| [`image-mode.md`](../../references/image-mode.md) | FRAME workflow and image platform routing |
| [`patterns-evaluation.md`](../../references/patterns-evaluation.md) | VISUAL image rubric and threshold |

---

## 5. SOURCE METADATA

- Group: Skill interactive routing
- Playbook ID: SIR-003
- Runtime: skill
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-interactive-routing/habit-shortcut-understood.md`
