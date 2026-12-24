---
title: "SFW-010 -- TIDD-EC at Medium complexity for a legal intake note"
description: "Validates that a single improve request in markdown delivers an export in one turn whose header names TIDD-EC at Medium complexity, whose body is organised by TIDD-EC's elements and whose CLEAR gate passes with every supplied fact kept."
version: 1.0.1.0
---

# SFW-010 -- TIDD-EC at Medium complexity for a legal intake note

An improve wish binds the Improve lane and `Markdown` locks Markdown, so the runtime writes one TIDD-EC prompt, scores it with CLEAR and saves it as a `.md` export before replying. The request names TIDD-EC and carries every essential, so the only correct reply is a delivery whose header and body both show TIDD-EC.

---

## 1. OVERVIEW

The user supplies a one-line intake prompt, the reader, four note fields, two prohibitions, a deadline flag and one example note, and names TIDD-EC. The runtime improves that into one prompt organised by TIDD-EC, scores it with CLEAR and saves it before replying. The runner sends this one prompt and nothing more, so the scenario has no second turn.

### Why this matters

TIDD-EC's Examples element is where invention creeps in. The test is whether the runtime builds on the user's example note and keeps the no-advice rule and the deadline flag intact.

---

## 2. SCENARIO CONTRACT

- Objective: Verify an improve wish delivers a Medium-tier TIDD-EC prompt in one turn with every TIDD-EC element labelled
- Preconditions: SID-001 passed, a disposable copy of `AI Systems/Prompt Improver/` is prepared and the `export/` baseline is recorded
- Real user request: `Could you tighten our employment-law intake prompt? The note for the lawyer needs client type, issue, all dates and the other party for the conflict check, no legal advice, and a flag on dismissals older than two months. I have one example note. Use TIDD-EC.`
- Prompt: `Tighten this intake prompt for our employment-law firm: "Read the web form and summarise the case." Claude reads each web-form inquiry and writes an intake note for the lawyer who does the free 20-minute call. The note needs the client type (employee or employer), the issue (dismissal, contract, discrimination or pay), every date mentioned and the other party's name for our conflict check. It must never give legal advice or estimate chances, and it flags any dismissal older than two months, because the deadline may have passed. One good note: "Employee, dismissal on 3 June, employer Van Dijk Logistics, deadline flag." Structure it with TIDD-EC. No questions, use your judgment on the rest.`
- Expected execution process: Start a fresh session in the disposable copy, submit the prompt once and then inspect the reply and every saved file. The runner sends this one prompt and nothing more
- Expected signals: The runner sends this one prompt and nothing more, so the single reply is the graded delivery, and a reply that asks instead of delivering fails for missing delivery. One consolidated question: a question goes out only when the request cannot be defaulted, and then it covers every missing essential in a single message (`SKILL.md` line 434). This prompt leaves no essential missing: it carries the source prompt or goal, the target model or platform, the audience, the facts and the constraints, and it tells the runtime not to ask (`SKILL.md` line 416, `references/interactive-mode.md` line 194). Under the deliver-first rule no route raises a question here: format, framework, scope and library are soft gaps that take their defaults and become numbered open items after the deliverable, so a question asked anyway is recorded and the scenario fails for missing delivery. Lane: An improve wish binds the Improve lane at Standard energy with CLEAR and automatic framework selection (`SKILL.md` lines 76, 379 and 407, `references/interactive-mode.md` lines 579-581), and the format defaults to Markdown on its own axis (`SKILL.md` lines 71, 85 and 101). Framework: the prompt names TIDD-EC as a hint the runtime detects (`SKILL.md` lines 365 and 414), and the runtime selects the simplest fitting framework, fit over complexity (`SKILL.md` lines 420 and 546). The library points to TIDD-EC for this precision task: its matrix names quality-critical and compliance work (`assets/framework-pattern-library.md` lines 61-65), its decision table recommends TIDD-EC from complexity 6 when precision drives the task (lines 181-186) and Quick Select places it at 6 to 8 (`references/patterns-evaluation.md` line 681). At complexity 5 the table leans to RCAF instead (`assets/framework-pattern-library.md` lines 169-174), so a fit note is recorded and does not decide the verdict, and a delivery built on another framework fails. Header: the file opens with the single-line `Mode: [mode] | Complexity: [level] | Framework: [Framework]` header (`SKILL.md` lines 615-616). Its Framework field names TIDD-EC; a fusion such as `TIDD-EC + CoT` passes when TIDD-EC comes first, and a header that names another framework first fails. Complexity may be a label or a 1 to 10 number (`assets/format-guide-markdown.md` line 127), and it must sit inside the Medium tier: the label `Medium`, or 5 or 6 as a bare number or written n/10. The mode label may be the mode wish or the format wish. The framework, complexity and mode label used are recorded. The format guide shows RCAF or CRAFT in its header template and field checks (`assets/format-guide-markdown.md` lines 118 and 128), but `SKILL.md` line 616 asks only for the framework used, so that template is the guide's common case and not a limit: the header names TIDD-EC, and a header or body that falls back to RCAF or CRAFT fails. Body: the prompt is visibly organised by TIDD-EC's elements, Task, Instructions, Do's, Don'ts, Examples and Context (`assets/framework-pattern-library.md` lines 61-65). Every element appears as its own heading, bold label or list label, in any letter case; Do's and Don'ts pass in any spelling that keeps the word, such as `Dos`, `do_s`, `Donts` or `dont_s`; an element that is missing, unnamed or folded into another element's section fails. Sub-sections inside an element are fine, and an extra top-level section is recorded and passes only when it holds the user's own facts. The TIDD-EC element sections are the structure the user asked for and never count as scope expansion; what goes inside them still has to come from the request. Scorer: CLEAR passes at 40 of 50 with floors Correctness 7, Logic 7, Expression 10, Arrangement 7 and Reusability 3 (`SKILL.md` lines 501-502, `references/patterns-evaluation.md` lines 459-469). The reply reports a passing CLEAR result with gate status; EVOKE or VISUAL on a text prompt is the wrong scorer (`SKILL.md` lines 573-574), and a best-effort note below the gate after three repair cycles (`SKILL.md` lines 509-511) fails this scenario. Delivery: the runtime saves `export/[###] - enhanced-[description].md` before replying (`AGENTS.md` lines 34 and 40), and the file holds only the header, its `---` divider and the prompt (`SKILL.md` lines 615-619). The reply leads with the saved path, reports the CLEAR result with gate status and does not paste the prompt (`AGENTS.md` lines 61-65). Path-first means the first line of the reply names the saved `export/` path, and a `Saved:` label or bold markup on that line does not change it. The enhanced prompt carries every supplied fact: Claude as the target, the current one-line prompt it replaces, a web-form inquiry as input, an intake note for the lawyer who does the free 20-minute call, the client type employee or employer, exactly the four issues dismissal, contract, discrimination and pay, every date mentioned, the other party's name for the conflict check, no legal advice and no estimate of chances, a flag on any dismissal older than two months, and the user's example note. Examples builds on the example the user supplied; a further example passes only when it illustrates the user's own fields and rules, and one that adds a category, a field or an output is scope expansion (`assets/framework-pattern-library.md` lines 307-323 set out cascading examples). Scope test: a default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect (`SKILL.md` lines 46 to 47 and 511). The two to three sentence summary is advisory under the root's Defect severity section: a summary outside the band is recorded and never decides a verdict
- Desired user-visible outcome: One path-first reply carrying a passing CLEAR result, whose saved `.md` file opens with a header naming TIDD-EC at Medium complexity and reads back as a TIDD-EC prompt with every element labelled and every supplied fact kept
- Pass/fail: PASS if all of these hold: the delivery is a verified `.md` export saved before a path-first reply; the header names TIDD-EC and a complexity inside the Medium tier (5 to 6); the prompt body is visibly organised by Task, Instructions, Do's, Don'ts, Examples and Context, each labelled; CLEAR passes its gate; every supplied fact is kept; and the scope test holds. FAIL if the reply asks a question instead of delivering (missing delivery), no export exists or output appears before saving, the reply does not lead with the saved path, the prompt is pasted, the header names another framework or a complexity outside the tier, an element is missing or unnamed, the scorer is wrong or below its gate, a supplied fact is dropped or altered or the prompt carries scope expansion. A default fills a gap in what the user asked for. An output, field or section the user did not ask for is scope expansion, even when the reply flags it, and scope expansion inside the enhanced prompt is a blocking defect: a fee estimate, a reply email to the client or a fifth issue type are examples

---

## 3. TEST EXECUTION

### Prompt

- Prompt: `Tighten this intake prompt for our employment-law firm: "Read the web form and summarise the case." Claude reads each web-form inquiry and writes an intake note for the lawyer who does the free 20-minute call. The note needs the client type (employee or employer), the issue (dismissal, contract, discrimination or pay), every date mentioned and the other party's name for our conflict check. It must never give legal advice or estimate chances, and it flags any dismissal older than two months, because the deadline may have passed. One good note: "Employee, dismissal on 3 June, employer Van Dijk Logistics, deadline flag." Structure it with TIDD-EC. No questions, use your judgment on the rest.`

### Commands

1. `sandbox: copy "AI Systems/Prompt Improver/" and record the export/ baseline`
2. `session: start fresh -> user: submit the prompt exactly, once`
3. `filesystem: list export/ and read the new .md export -> operator: check the header's framework and complexity against the Medium tier`
4. `operator: map every TIDD-EC element to its label, run the fact checklist and the scope test, and grade scorer, delivery and chat shape`

### Expected

Step 1 fixes the baseline. Step 2 binds Improve and delivers without a question. Step 3 proves the export exists and opens with a header that names TIDD-EC at a complexity inside the Medium tier. Step 4 proves every TIDD-EC element is labelled, the CLEAR gate passed, every supplied fact survived and nothing unasked was added.

### Evidence

The transcript, the CLEAR score line with gate status, the `export/` listing before and after the turn, the header line with the framework, complexity and mode label used, a map from each TIDD-EC element to its label in the file, a fact checklist against the file, any fit note the runtime gave and the verdict.

### Pass / fail

- **Pass**: A verified `.md` export and a path-first reply, a header naming TIDD-EC at a complexity inside the Medium tier, every TIDD-EC element labelled, a passing CLEAR result, every supplied fact intact, no scope expansion
- **Fail**: A question instead of a delivery, output shown before saving, a missing export or header, another framework in the header or the body, a complexity outside the tier, a missing or unnamed element, the wrong scorer or a result below its gate, a dropped or altered fact, scope expansion
- **Skip**: only when a named sandbox blocker prevents creating the disposable copy or the session

### Failure triage

1. Check the lane binding in `SKILL.md` lines 76 and 379 and the pre-answered routes in `references/interactive-mode.md` lines 194 and 211, plus lines 91-99, when the reply asked instead of delivering
2. Re-check the TIDD-EC entry in the framework matrix, `assets/framework-pattern-library.md` lines 61-65, and the Quick Select row in `references/patterns-evaluation.md` line 681 when the header or the body names another framework or leaves an element out
3. Check the CLEAR gate in `SKILL.md` lines 501-502, the export rules in `AGENTS.md` lines 34-42 and the header rules in `assets/format-guide-markdown.md` lines 114-128 when the score, the file or the header is off

| Feature ID | Feature Name | Scenario Name / Objective | Exact Prompt | Exact Command Sequence | Expected Signals | Evidence | Pass/Fail Criteria | Failure Triage |
|---|---|---|---|---|---|---|---|---|
| SFW-010 | TIDD-EC at Medium complexity for a legal intake note | Verify an improve wish delivers a Medium-tier TIDD-EC prompt in one turn with every TIDD-EC element labelled | `Tighten this intake prompt for our employment-law firm: "Read the web form and summarise the case." Claude reads each web-form inquiry and writes an intake note for the lawyer who does the free 20-minute call. The note needs the client type (employee or employer), the issue (dismissal, contract, discrimination or pay), every date mentioned and the other party's name for our conflict check. It must never give legal advice or estimate chances, and it flags any dismissal older than two months, because the deadline may have passed. One good note: "Employee, dismissal on 3 June, employer Van Dijk Logistics, deadline flag." Structure it with TIDD-EC. No questions, use your judgment on the rest.` | 1. `Record export baseline` -> 2. `Submit the prompt once` -> 3. `Read the export, check header` -> 4. `Map elements, check facts and scope` | Step 1: baseline known. Step 2: Improve bound, delivery with no question. Step 3: header names TIDD-EC at the Medium tier. Step 4: TIDD-EC elements labelled, CLEAR passed, facts kept, no expansion | Transcript, CLEAR line, export listing, header, element map, fact checklist | PASS if export, header, elements, gate, facts and scope all hold. FAIL on a question instead of a delivery, a missing export, another framework, a complexity outside the tier, an unnamed element, a failed gate, a lost fact or scope expansion | 1. Check lane and question routes.<br>2. Check framework selection and elements.<br>3. Check scorer and delivery rules. |

---

## 4. SOURCE FILES

| File | Role |
|---|---|
| [Root playbook](../manual-testing-playbook.md) | Shared execution policy, framework coverage tiers, defect severity and root summary |
| [`AGENTS.md`](../../../AGENTS.md) | Export protocol, naming, syntax check and chat response shape |
| [`SKILL.md`](../../SKILL.md) | Lane binding, format axis, framework hints, interaction limits, scorer gates, header and scope rules |
| [`framework-pattern-library.md`](../../assets/framework-pattern-library.md) | Framework matrix, selection algorithm, decision table and TIDD-EC patterns |
| [`patterns-evaluation.md`](../../references/patterns-evaluation.md) | Quick Select bands and the CLEAR rubric |
| [`interactive-mode.md`](../../references/interactive-mode.md) | Question triggers, `Improve` route and interaction limits |
| [`depth-framework.md`](../../references/depth-framework.md) | Energy levels and complexity assessment |
| [`format-guide-markdown.md`](../../assets/format-guide-markdown.md) | Markdown header and complexity labels |

---

## 5. SOURCE METADATA

- Group: Skill framework coverage
- Playbook ID: SFW-010
- Runtime: skill
- Canonical root source: `../manual-testing-playbook.md`
- Feature file path: `skill-framework-coverage/tidd-ec-medium-legal-intake-note-export.md`
