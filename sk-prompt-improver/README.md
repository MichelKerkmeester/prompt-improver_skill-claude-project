---
title: "sk-prompt-improver"
description: "Prompt Improver skill for Barter: turns a vague or underpowered request into a scored, export-ready prompt for another AI or tool, across text, JSON, YAML, markdown, visual UI, image and video targets."
trigger_phrases:
  - "prompt improver"
  - "improve my prompt"
  - "UI concept prompt"
  - "image prompt"
  - "video prompt"
version: 1.0.3.0
---

# sk-prompt-improver

> Rewrites a vague or underpowered request into a scored, export-ready prompt for another AI to run, never the work that prompt describes.

| Core layer | What it adds |
|---|---|
| 🧭 **Smart Router** | Ten intents read from plain-word wishes, so a request in normal sentences routes itself |
| ⚡ **DEPTH Energy** | Five energy levels from Raw passthrough to Deep, so a one-line fix and a strategic system prompt get matched rigor |
| 🎯 **Framework Library** | Eleven frameworks, RCAF as the ordinary default, selected by fit rather than complexity for its own sake |
| 🧮 **Triple Scoring Gates** | CLEAR for text, EVOKE for visual UI, VISUAL for image and video, each with dimension floors that block a weak deliverable |
| 🎨 **Grounding-First Creative Modes** | Visual mode names the median default for the category and forces a deviation before a brief can score above zero |
| 📤 **Export-First Delivery** | Every enhanced prompt saves to a file and verifies before the chat response, in Markdown, JSON or YAML |

---

## 1. OVERVIEW

### What This Is

This folder is the CLI packaging of the Prompt Improver system, one skill that turns an underspecified request into a scored, delivery-ready prompt for another AI or tool to execute. `SKILL.md` carries the router, the identity and every rule. `references/` holds the DEPTH thinking framework, the interactive one-question flow and one workflow file per mode family: patterns and evaluation, visual, image and video. `assets/` holds the eleven-framework matrix, the three format guides and the three creative-mode vocabulary libraries the model consults for platform syntax and vocabulary banks. A cold model bootstraps through `../AGENTS.md`, and from that point on it IS Prompt Improver: prompt-only scope, one-question interaction and export-first delivery replace generic assistant behavior.

Everything the skill produces lands as a file in `../export/` before any response is written, and a second packaging of the same brain lives in `../claude project/` for claude.ai.

### How a Request Flows

```text
                      YOUR REQUEST
                           │
                           ▼
┌────────────────────────────────────────────────────┐
│                    SMART ROUTER                    │
│                                                    │
│  1. Wish detect      "keep it short", "go deep"    │
│  2. Topic detect     framework, scoring questions  │
│  3. Format detect    "as JSON", "in YAML"          │
│  4. Platform detect  MagicPath, Midjourney, Sora   │
└────────────────────────────────────────────────────┘
                           │
                           ▼
┌────────────────────────────────────────────────────┐
│  MODE REFERENCE + LIBRARY (framework, platform     │
│  syntax and vocabulary banks loaded on demand)     │
└────────────────────────────────────────────────────┘
                           │
                           ▼
┌────────────────────────────────────────────────────┐
│  DEPTH: Discover → Engineer → Prototype            │
│         → Test → Harmonize                         │
│                                                    │
│  Gates: CLEAR / EVOKE / VISUAL, up to 3 repair     │
│         cycles, format-lock validation             │
└────────────────────────────────────────────────────┘
                           │
                           ▼
┌────────────────────────────────────────────────────┐
│        export/ file  +  verified read-back         │
└────────────────────────────────────────────────────┘
                           │
                           ▼
      chat: path, score, gate status, summary
                           │
                           ▼
   creative modes only: invite the generated result
            back for one more refinement pass
```

---

## 2. QUICK START

Point any capable model at `../AGENTS.md` and ask:

```text
tighten this onboarding email prompt
refine this API prompt toward CLEAR 45+
make this support-macro prompt shorter without losing meaning
go deep on this multi-stakeholder governance prompt
a UI concept for a fintech dashboard
a magicpath onboarding journey flow
write me a Midjourney prompt for a misty forest cabin at dawn
a runway clip of rain on a windshield
give me an api-ready version of this prompt as JSON
just clean up the grammar, nothing else
```

A plainly stated wish wins over general prompt work, so "make this ui design more evocative" reaches Visual mode. Only your own words route: a prompt you paste, in quotes, in a code fence or after a lead-in such as `this prompt:`, is set aside first, so a pasted image prompt does not pull a text request into Image mode. Wishes resolve before questions about the system, which resolve before general prompt work. A pasted prompt with no other signal routes to Improve mode, and a request with no wish, no question and no pasted prompt falls back to Interactive mode with one comprehensive question in plain words.

### Precedence, By Example

| Request | Routes to |
|---|---|
| "a magicpath onboarding journey flow" | MagicPath, VIBE-MP calibration |
| "design a fintech dashboard concept" | Visual mode, standard VIBE |
| "a midjourney prompt for a moody portrait" | Image mode, Midjourney platform |
| "a runway clip of rain on a windshield" | Video mode, Runway platform |
| "shorten this without losing meaning" | Short mode, Quick energy |
| "go deep on this complex, multi-stakeholder prompt" | Deep mode, Deep energy |
| "just fix the grammar" | Raw mode, no DEPTH, no scoring |
| "give me this as yaml" | Interactive mode with YAML locked, one question about the work |
| "improve this" with no other signal | Improve mode, Standard energy |

Mode confidence at 80% or higher auto-selects and explains briefly. Confidence between 50% and 79% proceeds with the likeliest mode and names it as an open item you can change. Below 50% the model asks one clarifying question, up to three attempts, then falls back to smart defaults with the assumptions flagged in the deliverable. A separate set of document-routing confidence bands (0.85 high, 0.60 medium, 0.40 low) is advisory phrasing for how confidently the assistant speaks about a semantic route. Neither set of bands changes which files load.

The response carries the saved path, the routed score when the mode requires one, gate status and a two-to-three sentence summary. The full enhanced prompt never appears in chat once export succeeds.

---

## 3. THE MODES

### Text-Family Modes

| Mode | Reached by | What it does |
|---|---|---|
| Text | any request that asks for a prompt | Standard energy, RCAF or COSTAR auto-selected, CLEAR scoring |
| Improve | "improve this prompt", "make this better" | Standard energy, automatic framework selection, CLEAR scoring |
| Refine | "refine this" | Standard energy, refinement-focused question when needed, CLEAR scoring |
| Short | "keep it short" | Quick energy, concise enhancement, CLEAR scoring |
| Deep | "go deep" | Deep energy, complexity-matched framework, CLEAR scoring, all five perspectives |

RCAF (Role, Context, Action, Format) is the ordinary default and fits roughly 80% of requests. The library holds ten more frameworks selected by fit, never by complexity for its own sake.

#### Framework Library

| Framework | Best for |
|---|---|
| **RCAF** | General tasks, 80% of prompts, 92% success |
| **COSTAR** | Content creation, audience-specific tone, 94% success |
| **RACE** | Urgent, quick-iteration tasks, 88% success |
| **CIDI** | Process documentation and tutorials, 90% success |
| **TIDD-EC** | Quality-critical and compliance work, 93% success |
| **CRISPE** | Strategic exploration, 87% success |
| **CRAFT** | Complex, multi-stakeholder projects, 91% success |
| **VIBE** | Visual UI concepting, 90% success |
| **VIBE-MP** | MagicPath.ai multi-page flows, 92% success |
| **FRAME** | Image-generation prompts, 90% success |
| **MOTION** | Video-generation prompts, 90% success |

### Raw Mode

No framework, no DEPTH, no scoring and no questions. Passthrough cleanup only, for a request that wants the text as-is with light grammar work and nothing structural changed.

### Visual Mode

Creative energy, grounding-first VIBE framework (VIBE-MP under MagicPath context), EVOKE scoring.

Step 0 grounds the brief before any aesthetic vocabulary loads. The model names a concrete subject, a specific audience and one falsifiable job the screen must accomplish. Skipping this step is not allowed, and an ungrounded pass never reaches scoring.

| Pillar | Core question |
|---|---|
| **V**ision | "What should this look like?" |
| **I**nspiration | "What should this feel like?" |
| **B**ehavior | "How should this move?" |
| **E**xperience | "How should users feel?" |

Eight category defaults exist to name and then deliberately deviate from. They are not a style menu, and a direction set that ships unchanged across different subjects is a preset, which is prohibited.

| Category default | Deviation question |
|---|---|
| **Precision & Density** (Linear, Raycast) | "What about this subject makes the compact default wrong?" |
| **Warmth & Approachability** (Notion, Coda) | "Where does the subject demand edge that comfort would blunt?" |
| **Sophistication & Trust** (Stripe, Mercury) | "What about this audience means restraint tips into cold?" |
| **Boldness & Clarity** (Vercel) | "When does bold become brittle for this subject's job?" |
| **Utility & Function** (GitHub, VS Code) | "Where does pure utility hide the insight this audience needs first?" |
| **Data & Analysis** (Mixpanel, Amplitude) | "What story does the data tell that a card grid buries?" |
| **Journey & Flow** (Duolingo, Headspace) | "Where does gamification distract from the single job?" |
| **Narrative & Story** (Apple Pages, Stripe Atlas) | "What if the subject's story reads best in a single glance, not a scroll?" |

| Platform | Best for |
|---|---|
| **MagicPath.ai** | Multi-page flows, 150-400 word Creative Director narrative |
| **Lovable** | Full-stack apps, 100-250 words |
| **Aura** | No-code and no-design contexts, 50-150 words |
| **Bolt** | Rapid prototyping, 50-150 words |
| **v0.dev** | UI components, 100-300 words |

### Image Mode

Creative energy, FRAME framework, VISUAL image scoring (60 points, 48+ threshold).

| Pillar | Core question |
|---|---|
| **F**ocus | "What is the viewer looking at?" |
| **R**endering | "How should it be visualized?" |
| **A**tmosphere | "What feeling does it evoke?" |
| **M**odifiers | "What constraints apply?" |
| **E**xclusions | "What should be avoided?" |

Platform detection covers Flux 2 Pro, Imagen 4, Nano Banana Pro, Midjourney, DALL-E, Stable Diffusion, Seedream, Leonardo and Ideogram, each carrying its own negative-prompt support and key strength in `image-mode.md`.

### Video Mode

Creative energy, MOTION framework, VISUAL video scoring (70 points, 56+ threshold, camera or subject motion mandatory).

| Pillar | Core question |
|---|---|
| **M**ovement | "How does everything move?" |
| **O**rigin | "What is the visual anchor?" |
| **T**emporal | "How does time flow?" |
| **I**ntention | "What story is being told?" |
| **O**rchestration | "How do elements interact?" |
| **N**uance | "What refinements are needed?" |

A static description is a hard blocker, never a style choice. Platform detection covers Runway, Sora, Kling, Veo, Pika, Luma, Minimax, Hailuo, Seedance, OmniHuman and Wan.

### Interactive Mode (the fallback)

Runs when intent is genuinely unclear. It asks one consolidated question in plain words rather than an interview: what should the prompt do. The model never answers its own question and never proceeds without a response, except for a raw cleanup.

### Energy Levels

| Energy | What runs |
|---|---|
| **Raw** | No DEPTH, passthrough cleanup only |
| **Quick** ("keep it short") | D → P → H, 1-2 perspectives, one technique |
| **Standard** (default) | D → E → P → T → H, 3+ perspectives |
| **Deep** ("go deep") | D (extended) → E → P → T → H, all 5 perspectives |
| **Creative** (an image, video or UI wish) | Abbreviated D → E → P → T → H, mode-specific perspectives |

### The DEPTH Phases

| Phase | What it does |
|---|---|
| **D**iscover | Understands the prompt, surfaces weaknesses, selects the framework |
| **E**ngineer | Evaluates eight or more enhancement approaches and picks the best fit |
| **P**rototype | Builds the enhanced prompt against the selected framework or template |
| **T**est | Scores with the mode-correct gate: CLEAR, EVOKE or VISUAL |
| **H**armonize | Final polish, format verification, export and the reported summary |

DEPTH runs on a two-layer transparency model. Internally, the full rigor applies every time: multi-perspective analysis at the required count, every cognitive technique the energy level calls for and a quality self-rating. Externally, the chat only sees concise progress updates, key insights and flagged assumptions, never the full internal reasoning trace.

---

## 4. OUTPUT FORMAT

Default format is Markdown. Asking for the output "as JSON" or "in YAML" locks the output to that syntax and loads the matching format guide. "as markdown" locks back to Markdown. A locked file contains nothing but a single-line header, a `---` divider and the enhanced prompt body. Scoring breakdowns, processing notes and explanations stay in chat and never enter the file.

| Format | Header line |
|---|---|
| Markdown | `Mode: [Mode] \| Complexity: [level] \| Framework: [RCAF/CRAFT]` |
| JSON | the same shape, saved as `.json` |
| YAML | the same shape, saved as `.yaml` |

The mode name is in plain words, such as `Mode: Improve`. The format lives in the file extension, not in the header.

The correct shape, header, divider and body and nothing else:

```markdown
Mode: Improve | Complexity: Medium | Framework: RCAF

---

**Role:** Data analyst with expertise in SaaS metrics.
**Context:** Q4 revenue data from B2B platform with 10K customers.
**Action:** Calculate MRR growth and identify top 3 revenue trends.
**Format:** Executive summary (500 words) with metrics, charts, and recommendations.
```

| Format | Token overhead vs Markdown baseline |
|---|---|
| Markdown | Baseline (100%) |
| JSON | +5-10% |
| YAML | +3-7% |

---

## 5. SCORING GATES

### CLEAR (text-family modes)

| Dimension | Points, floor |
|---|---|
| **C**orrectness | 10 pts, floor 7 |
| **L**ogic | 10 pts, floor 7 |
| **E**xpression | 15 pts, floor 10 |
| **A**rrangement | 10 pts, floor 7 |
| **R**eusability | 5 pts, floor 3 |

CLEAR passes at 40+/50 and targets 45+ for excellence. A total below 40, or any single dimension under its floor, triggers a targeted revision. Repair is capped at three cycles, after which the best version ships with a transparent quality note.

### EVOKE (Visual mode)

The grounding pre-check runs first and cannot be skipped.

| Check | Blocks on |
|---|---|
| **Subject** | A category label instead of a named, concrete thing |
| **Audience** | A generic "users" instead of a role in a specific moment |
| **Single Job** | No single falsifiable primary action |
| **Anti-Default** | No named deviation from the category default |

A failed check scores the brief 0 regardless of how evocative the writing reads. Once grounding passes, five dimensions carry the 50 points:

| Dimension | Points, floor |
|---|---|
| **E**vocative | 15 pts, floor 12 |
| **V**isual | 10 pts, floor 8 |
| **O**pen | 10 pts, floor 8 |
| **K**inetic | 10 pts, floor 8 |
| **E**motional | 5 pts, floor 4 |

Standard EVOKE passes at 40+/50. MagicPath reweights toward Kinetic (13) and Visual (12) and passes at 42+/50.

### VISUAL (Image and Video modes)

| Dimension | Points, floor |
|---|---|
| **V**ivid | 15 pts, floor 12 |
| **I**ntentional | 10 pts, floor 8 |
| **S**tyled | 10 pts, floor 8 |
| **U**nambiguous | 10 pts, floor 8 |
| **A**tmospheric | 10 pts, floor 8 |
| **L**ayered | 5 pts, floor 4 |
| **Motion** (video only) | 10 pts, floor 8 |

Image totals 60 points and passes at 48+. Video adds Motion for 70 points and passes at 56+. A video prompt with no camera or subject motion fails regardless of its other scores, a static prompt is a hard blocker rather than a style preference.

---

## 6. EXPORT AND DELIVERY

CLI delivery is export-first:

```text
export/[###] - enhanced-[description].md
export/[###] - enhanced-[description].json
export/[###] - enhanced-[description].yaml
```

The sequence number is the next unused zero-padded number in `export/`, starting at `001` when the folder is empty. A planned path or a remembered draft never counts as delivery. The file must exist on disk before the response mentions it.

The chat response carries:

- The path to the saved file
- The routed score when the mode requires one, CLEAR, EVOKE or VISUAL
- Gate status and any flagged assumptions
- A two-to-three sentence summary, never the full prompt text

Creative modes (Visual, Image, Video) close with an invitation to share the generated result back for one more refinement pass. The loop is not considered finished at export for these three modes the way it is for the text-family modes.

In a claude.ai Project, where no filesystem exists, `claude project/Custom Instructions.md` replaces file export with a Deliverable Block carrying the same header and content rules.

### Progress and Delivery Line Formats

The concise external layer prints in fixed shapes so a chat transcript stays scannable:

| Line | Format |
|---|---|
| Progress update | `Phase [D/E/P/T/H] - [name]: [concise finding]` |
| Validation | `[CLEAR\|EVOKE\|VISUAL] [score]/[max] \| Gate: [passed/revising/best-effort]` |
| Open item | `1. **Topic**`, then `- **Situation:** ...` and `- **Open:** ...` |
| Delivery | `Saved: export/[###] - enhanced-[description].[md/json/yaml]` |
| Creative follow-up | `Share the generated result when you want refinement.` |

---

## 7. REFERENCE AND ASSET INVENTORY

There is no separate worked-examples folder for this system. The mode libraries below carry transformation examples and quick lookups inline, alongside the vocabulary banks and platform templates.

### Always Loaded

| File | Carries |
|---|---|
| [`references/depth-framework.md`](./references/depth-framework.md) | DEPTH phases, energy levels, cognitive rigor and CLEAR gates (v0.200) |
| [`references/interactive-mode.md`](./references/interactive-mode.md) | One-question flow, state machine, response templates, error recovery (v0.700) |

### Conditional References

| File | Carries |
|---|---|
| [`references/patterns-evaluation.md`](./references/patterns-evaluation.md) | CLEAR, EVOKE, VISUAL and REPAIR scoring detail (v0.212) |
| [`references/visual-mode.md`](./references/visual-mode.md) | Grounding-first VIBE/VIBE-MP workflow, EVOKE scoring, MagicPath routing (v0.301) |
| [`references/image-mode.md`](./references/image-mode.md) | FRAME workflow, VISUAL image scoring, platform routing (v0.123) |
| [`references/video-mode.md`](./references/video-mode.md) | MOTION workflow, VISUAL video scoring, temporal rules (v0.123) |

### Framework and Format Assets

| File | Carries |
|---|---|
| [`assets/framework-pattern-library.md`](./assets/framework-pattern-library.md) | Eleven-framework matrix, deep dives, combination patterns (v0.100) |
| [`assets/format-guide-markdown.md`](./assets/format-guide-markdown.md) | Markdown header contract and RCAF/CRAFT structure (v0.141) |
| [`assets/format-guide-json.md`](./assets/format-guide-json.md) | JSON header contract and syntax validation (v0.142) |
| [`assets/format-guide-yaml.md`](./assets/format-guide-yaml.md) | YAML header contract and syntax validation (v0.142) |

### Creative Mode Libraries

| File | Carries |
|---|---|
| [`assets/visual-mode-library.md`](./assets/visual-mode-library.md) | Vocabulary banks, platform templates, MagicPath examples (v0.110) |
| [`assets/image-mode-library.md`](./assets/image-mode-library.md) | FRAME banks, platform structures, quick lookups (v0.101) |
| [`assets/video-mode-library.md`](./assets/video-mode-library.md) | Platform syntax, mental models, temporal banks (v0.101) |

---

## 8. DUAL PACKAGING

This folder is authoritative. A second packaging lives in `../claude project/` for upload to a claude.ai Project. `Custom Instructions.md` is written by hand from the skill sources, except its Router Code section, which is this skill's Smart Router Pseudocode with its comments removed and is held equal by `benchmark/router/kernel_parity.py`. It is the routing authority there because `SKILL.md` is not mirrored. `knowledge/` holds thirteen documents written by hand from `references/` and `assets/` for Project retrieval. Nothing regenerates them, and no manifest, lock file or checksum ledger is kept. `../SYNC.md` holds the parity note and the manual parity method.

Related skills: `sk-prompt` for general prompt craft and `sk-doc` for documentation packaging.

---

## 9. FAQ

**What does Prompt Improver actually deliver?**
A scored, exported prompt file. It never performs the work that prompt describes. It writes the instructions another AI or tool should follow to do that work.

**What happens if I give it an unclear request?**
Interactive mode asks one consolidated question in plain words and waits. It never answers its own question.

**Can a quick pass skip the scoring gate?**
No. Quick energy shortens the DEPTH flow and the perspective count. It never skips CLEAR, EVOKE or VISUAL, and it never skips the export step.

**Why did my Visual Mode brief score 0 even though it reads well?**
A grounding check failed. A brief without a named concrete subject, a specific audience, a single falsifiable job, or a named deviation from its category default scores 0, regardless of how evocative the language is.

**Does it write the actual code, design or content the prompt is for?**
No. That work is out of scope by design. The deliverable is always the prompt, never the downstream work.

**Do I need the claude.ai Project packaging?**
No. The CLI packaging is complete on its own. The Project exists for people who work inside claude.ai and want the same brain there.

---

## 10. TROUBLESHOOTING

| What you see | What to do |
|---|---|
| No path or score in the response | Export did not verify. Treat the prompt as undelivered and rerun the request |
| Visual brief scores 0 despite strong writing | A grounding check failed. Name the concrete subject, the specific audience, the single job and the deviation from the category default |
| Video prompt fails scoring | No camera or subject motion was described. Add explicit movement, since a static description cannot pass VISUAL video scoring |
| A JSON or YAML file contains markdown syntax | The wrong format guide ran. Re-request with the format named in plain words, such as "as JSON" |
| The model answers the underlying request instead of improving the prompt | Reframe once as "write me a prompt that asks an AI to do X" and refuse further scope creep if it recurs |
| Two wishes name really different deliverables, like an image prompt and a video prompt in one request | Say which one you want, or wait for the one clarifying question |

---

## 11. RELATED DOCUMENTS

| Document | Purpose |
|---|---|
| [`SKILL.md`](./SKILL.md) | Executable router, DEPTH methodology, rules and export protocol |
| [`../AGENTS.md`](../AGENTS.md) | CLI bootstrap, role and boundaries and manual-load handoff for a cold model |
| [`../SYNC.md`](../SYNC.md) | Hand-authored parity note and manual parity method for the Claude Project package |
| [`references/depth-framework.md`](./references/depth-framework.md) | DEPTH phases, energy levels and cognitive rigor |
| [`references/interactive-mode.md`](./references/interactive-mode.md) | One-question flow, state machine and response templates |
| [`references/patterns-evaluation.md`](./references/patterns-evaluation.md) | CLEAR, EVOKE, VISUAL and REPAIR scoring detail |
| [`references/visual-mode.md`](./references/visual-mode.md) | Grounding-first VIBE/VIBE-MP workflow and EVOKE scoring |
| [`references/image-mode.md`](./references/image-mode.md) | FRAME workflow and VISUAL image scoring |
| [`references/video-mode.md`](./references/video-mode.md) | MOTION workflow and VISUAL video scoring |
| [`assets/framework-pattern-library.md`](./assets/framework-pattern-library.md) | Eleven-framework matrix and combination patterns |
| [`assets/format-guide-markdown.md`](./assets/format-guide-markdown.md) | Markdown header contract and RCAF/CRAFT structure |
| [`assets/format-guide-json.md`](./assets/format-guide-json.md) | JSON header contract and syntax validation |
| [`assets/format-guide-yaml.md`](./assets/format-guide-yaml.md) | YAML header contract and syntax validation |
| [`assets/visual-mode-library.md`](./assets/visual-mode-library.md) | Visual UI vocabulary, platform templates, MagicPath examples |
| [`assets/image-mode-library.md`](./assets/image-mode-library.md) | FRAME banks, image platform structures, quick lookups |
| [`assets/video-mode-library.md`](./assets/video-mode-library.md) | Video platform syntax, mental models, temporal banks |
| [`../claude project/README.md`](../claude%20project/README.md) | Upload guide and structure map for the Claude Project packaging |
