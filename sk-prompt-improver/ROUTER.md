---
title: "sk-prompt-improver Router"
description: "Sibling router for sk-prompt-improver: the wish patterns, the phase detection, the resource map, the Smart Router Pseudocode and the confidence and mode rules a reader parses first."
trigger_phrases:
  - "sk-prompt-improver router"
  - "sk-prompt-improver routing"
importance_tier: normal
contextType: general
version: 1.0.0.0
router_state: active
skill_pointer: SKILL.md
---

# sk-prompt-improver Router

The machine router for [`SKILL.md`](./SKILL.md). `SKILL.md` keeps the short routing prose and the
link that points here, and this file holds the routing detail and the machine-readable declaration
a reader parses to decide what loads.

---

## 1. OVERVIEW

A request to write, improve, refine, shorten, deepen or score a prompt, or to draft a visual, image or video generation prompt, reaches sk-prompt-improver, and this router binds it to one primary intent and one output format. People write in normal sentences in English or Dutch, so the router reads wishes in plain words instead of command tokens. Each intent loads its lane from `references/` and `assets/` on top of the always-loaded DEPTH framework and interactive mode, and the matching format guide joins it when a format is locked.

The router answers one question: given a request, which skill-local resources load, in what order and what happens when nothing matches. The Claude Project kernel ends with the Smart Router Pseudocode below minus its comments, and `benchmark/router/kernel_parity.py` holds the two equal. The pseudocode is the routing decision core: normalization, the pasted-prompt strip, the wish and topic patterns, the detection order and the route fields. Resource loading is specified in the Resource Domains and Loading Levels prose in Section 3 and executed, with every path discovered and guarded against the live inventory, by the executable contract in `benchmark/router/route_contract.py`.

---

## 2. INTENT MODEL

### Phase Detection

Resolve the route in a fixed order, reading the pasted prompt, the wishes, the format, the target platform and the missing context as you go, then load only what the bound intent needs.

0. **Set the pasted prompt aside.** The prompt the user wants improved is the thing to work on, never a routing signal, because its words describe the target AI's task. A fenced block and a quoted span of three or more words are the pasted prompt. With neither present, the text after a `prompt:` lead-in, up to the next blank line, is the pasted prompt. A quoted span of one or two words, such as `"midjourney"`, is the user naming something and stays. Every later step reads only what is left, so `Improve this prompt: "Write a blog post about photo editing"` routes as text work, never Image. A pasted prompt with no other signal routes to Improve.
1. **Read the wishes in plain words.** The user's own words carry wishes about the way of working and the deliverable: "keep it short", "go deep", "just clean it up", "a prompt for a photo of ...", "a UI concept for v0", "as JSON". Every pattern matches on word boundaries, never as a substring, so `quick` is not in `quicksand` and `ask` is not in `basket`. Curly apostrophes phones type (`’`) are read as straight ones before any matching and any negation check. A negator within two words before a match cancels it, but only inside its own clause: a comma, full stop, semicolon, colon or line break ends it, so "this is not a quick one", "no JSON please" and "geen haast" switch nothing on while "no problem, make it short" is a short wish.
2. **A word about the subject is not a wish.** The patterns match wish grammar ("a quick version", "keep it quick", "go deep", "just a rough version") and not an adjective in front of a product noun, so "our quick checkout" is ordinary prompt work, "a bug in the deep link" is not a deep pass and "a system prompt" is not a wish for Deep. "raw" before a subject noun ("raw data", "raw images") is a subject, also at the start of the message. An energy word right before "prompt" ("a deep prompt", "a short prompt", "korte prompt") is the wish; behind "prompt" with its own noun ("a prompt for short stories") it is the subject. Platform and method words that are also normal words (wan, bolt, aura, clip, motion, race, craft, clear, ask, structure, system) count only when the sentence uses them as the platform or the method. Dutch words count as strongly as English in every mode, Dutch compounds match as a word ending (productfoto), a plural s, 's or en reads as the same word, and short forms people type (pic, img, vid, pls, u, asap) read as the words they stand for.
3. **One primary intent, wishes first.** A plainly stated wish wins over general prompt work, so a generic word such as "prompt" never outvotes a specific wish in the same sentence. Raw wins over every other wish because it asks for no enhancement at all. A medium wish (image, video, UI concept, MagicPath) wins over an energy wish (quick, deep) because it names the deliverable. Two wishes on the energy axis pull against each other (quick and thorough) and take the normal default, which the reply names as an open item, never a question about modes. Two wishes for really different deliverables (image and video) keep the asking behavior and route to Interactive Mode. A request to animate or move an existing picture is Video, also without the word prompt; the picture inside such a phrase is the source material, not the deliverable, so it never reads as an Image wish. A platform named after "for", "in", "on", "using", "with", "via", "voor" or "met", also followed by a comma or at the end, counts as the platform.
4. **Questions about the system come next.** With no wish fired, a question about frameworks, scoring or the thinking method routes to its meta intent. A request for a conversation routes to Interactive Mode.
5. **General prompt work is the default.** Anything that asks for a prompt, improves one, describes a task or names a work product ("an ad about ...", "a poem about ...", "een advertentie voor ...") takes the default text lane, because this system turns a named work product into a prompt. A pasted prompt with no other signal routes to Improve, because the prompt is itself the request. A described task with no pasted prompt, such as "I need something that summarizes customer calls", is prompt work and takes the default, not a question.
6. **Lock the format independently.** "as JSON", "in YAML", "json please" or "json pls" and a bare format word at the start of the message select the output format on their own axis and never compete with the mode intent for the primary route. "no JSON please" locks nothing. "for our API" names no format and stays Markdown with an open item.
7. **Disambiguate once when unsure.** A request with no wish, no meta question, no prompt word and no pasted prompt routes to Interactive Mode: ask one comprehensive question that offers the choices in plain words, then wait. Never invent the mode, never ask for a command and never ask the user to pick a mode or an energy level by name. After 3 unresolved clarification attempts, use smart defaults and list them as open items instead of asking a fourth time.
8. **Load the lane.** Load the ALWAYS set, the bound intent's resources and the matching format guide, discovered and guarded at call time.

### Confidence Thresholds

The deterministic oracle characterizes the lane decision only: `explicit`, `semantic` or `fallback`. `explicit` means the user plainly named the intent in words, `semantic` means a topic word or the default rule derived it. `fallback` means nothing fired. The percentage bands below are advisory phrasing for how confidently the assistant speaks about a `semantic`-sourced route. They are not a fourth lane and never change which resources load.

High document-routing confidence is `0.85` or higher.
Medium document-routing confidence is `0.60` or higher.
Low document-routing confidence is `0.40` or higher.
Fallback confidence is below `0.40`.
Signal-based mode auto-detection uses separate user-facing boundaries.
At `80%+` mode confidence, auto-select the mode and explain briefly if useful.
At `50-79%` mode confidence, proceed with the likeliest mode and name it as an open item the user can change.
Below `50%` mode confidence with no pasted prompt, ask one clarifying question, up to 3 clarification attempts total.
If confidence still fails after 3 attempts, use smart defaults and list each one as an open item.

### Wish and Topic Signals

Every pattern below is matched on a word boundary and never as a substring. It folds into the intent it names. Wish grammar earns the source `explicit`, topic words earn `semantic`. The patterns are the floor, not the ceiling: when the sentence clearly means something they miss, follow the meaning and keep every hard rule.

Raw wishes: "raw" as a standalone way of working ("raw", "raw mode", "raw please", "keep it raw", "go raw" — but not before a subject noun such as "raw data"), "just clean it up", "just fix or only fix the typos", "change nothing", "do not change", "don't change", "no scoring", "no questions", "no validation", "alleen typefouten" and "passthrough".
Short wishes: "keep it short", "a quick version", "quickly", "shorter", "a minor tweak", "cut this down", "shorten", "concise", "a rough version", "snel", "even snel", "houd het kort", "korter", "haast", "asap" (a trailing please-word is politeness, not part of the request: "short please", "kort graag") and an energy word right before "prompt" ("a short prompt", "korte prompt"), unless negated.
Deep wishes: "go deep", "deep dive", "think it through", "thorough", "this is complex", "grondig", "comprehensive" and an energy word right before "prompt" ("a deep prompt", "diepe prompt").
Refine wishes: "refine", "optimise", "optimize" and "verfijn".
Text and improve wishes: "text mode", "prompt mode" and "improve mode".
Visual UI wishes: "UI concept", "UI design", "landing page design", "dashboard concept" and "design a ..." before a UI noun. Lovable, Aura, Bolt and v0 count in platform position, including after "voor" and "met".
MagicPath topics: MagicPath, magic path, multi-page flow, user journey and pathfinding.
Image wishes and topics: "make me an image prompt", "image prompt", "a photo of ...", "a photo van ..." and a photo word at the end of the request. Dutch image words (foto, afbeelding, plaatje, tekening, portret, also as a compound ending such as productfoto), the short forms pic and img, and plurals count the same. Midjourney, DALL-E, Stable Diffusion, SDXL, Flux, Flux 2, Imagen, Nano Banana, Seedream, Ideogram, Leonardo and Firefly count in platform position, including after "voor" and "met".
Video wishes and topics: "make me a video prompt", "video prompt", "image to video", "foto naar video", "a clip of ...", "a clip van ..." and "a video of ...". A request to animate or move an existing picture ("animate this photo", "animer deze foto", "laat deze afbeelding bewegen") is Video. Dutch video words (film, animatie, opname), the short form vid, and plurals count the same. Runway, Sora, Kling, Veo, Pika, Luma, Ray3, Minimax, Hailuo, Seedance, OmniHuman, Wan and Gen-4 count in platform position, including after "voor" and "met".
Framework questions: framework, RCAF, COSTAR, TIDD-EC, CIDI, CRISPE and RISEN. CRAFT and RACE count in method position.
Scoring questions: score, scoring, rating, assessment and evaluate. CLEAR, EVOKE and VISUAL count before score, scoring, gate or rubric.
Thinking questions: depth thinking, thinking method, DEPTH framework, rigor and cognitive.
Conversation requests: conversation, clarify, dialog, gather, interactive, ask me and questions first.
Default signals: the word "prompt", an improve verb, a pasted prompt, a described task, or a named work product without the word prompt ("an ad about ...", "a poem about ...", "een advertentie voor ...", "een gedicht over ...") — all take general prompt work and no question.

### Routing Workflow

1. Set the pasted prompt aside.
2. Read the wishes in the user's own words on word boundaries, with negation.
3. Resolve conflicts: two energy wishes take the normal default. Two wishes for really different deliverables ask which one.
4. With no wish fired, read questions about frameworks, scoring, the thinking method or a conversation.
5. With nothing fired, take general prompt work as the default for anything that asks for a prompt or describes a task.
6. Detect the format wish independently from the mode.
7. Detect the target platform for visual, image or video intents.
8. Load the ALWAYS references.
9. Load the bound intent's mode reference before its mode library.
10. Load the format guide when the format is `json`, `yaml` or an explicit markdown wish.
11. If a wish resolved the route, process immediately and disclose the route briefly if useful.
12. If no wish, no meta question, no prompt word and no pasted prompt fired, enter Interactive Mode and ask one comprehensive question in plain words.
13. If still ambiguous after 3 clarification attempts, use smart defaults and list each one as an open item.

The pseudocode in Section 3 names the canon's fallback marker in its own words: the `INTERACTIVE` lane with source `fallback` is the `UNKNOWN_FALLBACK` route, taken when two wishes name really different deliverables or when nothing else binds. Resource loading is specified in the Resource Domains and Loading Levels prose and executed, with every path discovered and guarded against the live inventory, by the executable contract in `benchmark/router/route_contract.py`.

### Mode Mapping

Raw uses no framework, no scoring and Raw energy.
Text uses RCAF/COSTAR, CLEAR and Standard energy.
Improve uses automatic framework selection, CLEAR and Standard energy.
Refine uses automatic framework selection, CLEAR and Standard energy.
Short uses automatic framework selection, CLEAR and Quick energy.
Deep uses complexity-matched framework selection, CLEAR and Deep energy.
Visual uses VIBE or VIBE-MP, EVOKE and Creative energy; it grounds the subject first (Step 0) and an anti-default grounding gate rejects briefs that read as templated defaults.
MagicPath uses VIBE-MP, EVOKE 42+ and Creative energy.
Image uses FRAME, VISUAL image scoring and Creative energy.
Video uses MOTION, VISUAL video scoring and Creative energy.

### Platform Detection

MagicPath has priority over generic visual routing.
Image platform detection includes Flux, Imagen, Nano Banana, Midjourney, DALL-E, Stable Diffusion, Seedream, Leonardo, Ideogram, Firefly and Runway image.
Video platform detection includes Runway, Sora, Kling, Veo, Pika, Luma, Minimax, Hailuo, Seedance, OmniHuman and Wan.
A platform counts in platform position: after "for", "in", "on", "using", "with", "via", "voor" or "met", before the word "prompt", or alone as the whole message, also when a comma or the end of the message follows it.
Full platform syntax stays in the corresponding mode reference and library.

---

## 3. MACHINE ROUTER

The machine-readable projection of the intent model above: the wish patterns and the Smart Router Pseudocode, the routing decision core. The resource domains and loading levels are the prose in this section; the executable contract in `benchmark/router/` discovers the live inventory and guards every path at load time. This section is the last in the file.

### Primary Detection Signal

Detect the routed intent and lock the output format before loading references. Mode and format are independent axes: a wish always wins the intent axis over general prompt work, a format wish always wins the format axis and neither steals the other's decision.

```text
"just clean it up" / "only fix the typos" / "raw"  -> Raw Mode      -> Raw energy, no scoring
"keep it short" / "a quick version" / "snel"       -> Short Mode    -> Quick energy, CLEAR
"go deep" / "thorough" / "grondig"                 -> Deep Mode     -> Deep energy, CLEAR
"refine this" / "optimise"                         -> Refine Mode   -> Standard energy, CLEAR
"text mode" / "prompt mode"                        -> Text Mode     -> Standard energy, CLEAR
"improve mode"                                     -> Improve Mode  -> Standard energy, CLEAR
"UI concept" / "landing page design in Lovable"    -> Visual Mode   -> Creative energy, EVOKE
"MagicPath" / "multi-page flow"                    -> MagicPath     -> Creative energy, EVOKE
"make me an image prompt" / "a photo of ..."       -> Image Mode    -> Creative energy, VISUAL
"make me a video prompt" / "image to video"        -> Video Mode    -> Creative energy, VISUAL
"as JSON" / "in YAML" / "markdown please"          -> locks the format (independent of mode)
a wish fired                                       -> that intent, source explicit or semantic
a question about framework, scoring or thinking    -> meta intent, source semantic
asks for a prompt, describes a task or names a work product -> Text Mode default, source semantic
a pasted prompt alone                              -> Improve Mode (the prompt is the request)
two energy wishes (quick and thorough)             -> normal default, the reply names it
two deliverables that really differ (image, video) -> Interactive Mode (ask which one)
nothing fired                                      -> Interactive Mode (one comprehensive question)
```

### Resource Domains

The router discovers markdown resources recursively from `references/` and `assets/` and then applies intent scoring.

```text
references/...   operating docs: DEPTH framework, interactive intelligence, mode workflows, patterns and evaluation
assets/...       copy/apply material: framework pattern library, mode libraries, format guides
```

- `SKILL.md` contains identity, rules, command dispatch and the routing contract; it is never itself a loadable resource.
- `references/depth-framework.md` contains DEPTH phases, energy levels, cognitive rigor and detailed CLEAR gates.
- `references/interactive-mode.md` contains the one-question state machine, conversation templates and recovery patterns.
- `references/patterns-evaluation.md` contains the enhancement patterns and the CLEAR, EVOKE, VISUAL and REPAIR rubrics; `assets/framework-pattern-library.md` holds the framework matrix and selection algorithms.
- `references/visual-mode.md` and `assets/visual-mode-library.md` cover the grounding-first Visual Mode, VIBE/VIBE-MP workflow, MagicPath routing and reusable UI vocabulary.
- `references/image-mode.md` and `assets/image-mode-library.md` cover FRAME workflow, VISUAL image scoring, image platform routing and FRAME banks.
- `references/video-mode.md` and `assets/video-mode-library.md` cover MOTION workflow, VISUAL video scoring, video platform routing and temporal banks.
- `assets/format-guide-markdown.md`, `assets/format-guide-json.md` and `assets/format-guide-yaml.md` carry the syntax and delivery rules for their locked format.

### Resource Loading Levels

| Level       | When to Load                | Resources                                                        |
| ----------- | ---------------------------- | ------------------------------------------------------------------ |
| ALWAYS      | Every skill invocation       | `references/depth-framework.md`, `references/interactive-mode.md` |
| CONDITIONAL | If intent or format matches  | `references/patterns-evaluation.md`, `assets/framework-pattern-library.md`, `references/visual-mode.md`, `assets/visual-mode-library.md`, `references/image-mode.md`, `assets/image-mode-library.md`, `references/video-mode.md`, `assets/video-mode-library.md`, `assets/format-guide-markdown.md`, `assets/format-guide-json.md`, `assets/format-guide-yaml.md` |
| ON_DEMAND   | Only on explicit request     | None beyond the CONDITIONAL set today; archived `z_legacy/` material (when present) is out of routing scope entirely and is never loaded by the router |

### Smart Router Pseudocode

```python
import re

# People write in normal sentences, in English or Dutch, so the router reads
# wishes in plain words on word boundaries, never as substrings and never
# inside the pasted prompt. Each pattern carries the source it earns:
# "explicit" when the sentence plainly states the wish, "semantic" when a
# topic word only implies the intent. A word about the subject is not a wish
# about the way of working, so the patterns match wish positions and not an
# adjective in front of a product noun. The patterns are the floor: when the
# sentence clearly means something they miss, follow the meaning and keep
# every hard rule. Dutch counts as strongly as English. Short forms people
# type (pic, img, vid, pls, u, asap) read as the words they stand for, Dutch
# compounds match as a word ending (productfoto), and a plural s, 's or en
# reads as the same word.
_PREPS = r"for|in|on|using|with|via|voor|met"
_ASK = r"(?:i\s+need|i\s+want|we\s+need|make\s+me|give\s+me|write\s+me|create\s+me|get\s+me)"
_IMAGE_PLATFORMS = r"midjourney|dall-e|dalle|stable\s+diffusion|sdxl|flux\s+2|flux|imagen|nano\s+banana|seedream|ideogram|leonardo|firefly"
_VIDEO_PLATFORMS = r"runway|sora|kling|veo|pika|luma|ray3|minimax|hailuo|seedance|omnihuman|wan|gen-4"
_UI_PLATFORMS = r"lovable|aura|bolt|v0|v0\.dev"
_UI_WORDS = r"prompt|design|concept|ui|app|screen|page|dashboard"
_IMAGE_WORDS = r"photo|picture|image|portrait|shot|illustration|illustratie|logo|artwork|drawing|pic|img|\w*foto|\w*afbeelding|\w*plaatje|\w*tekening|\w*portret"
_VIDEO_WORDS = r"clip|video|motion|animation|footage|reel|film|vid|animatie|opname|\w*film|\w*video"
_PLURAL = r"(?:'s?|s|en)?"
_ANIMATE = r"animate\w*|animee?r\w*|mov(?:e|es|ing)|beweg\w*"
# A request to animate or move an existing picture is Video, also without the
# word prompt. The picture inside such a phrase is the source material, not
# the deliverable, so an Image match inside the phrase never counts.
_ANIMATE_PATTERNS = [
    r"\b(?:" + _ANIMATE + r")\b\s+(?:this|that|the|my|our|deze|het|een)\b[^.!?,;:\n]{0,30}?\b(?:" + _IMAGE_WORDS + r")" + _PLURAL + r"\b",
    r"\b(?:" + _IMAGE_WORDS + r")" + _PLURAL + r"\b[^.!?,;:\n]{0,30}?\b(?:" + _ANIMATE + r")\b",
]

WISH_PATTERNS = {
    "RAW": {"explicit": [
        r"\braw\b(?=[^a-z]*(?:mode\b|please\b|pls\b|$))",
        r"\b(?:keep\s+it|go|stay)\s+raw\b",
        r"\bjust\s+clean\b",
        r"\b(?:only|just)\s+fix\b",
        r"\b(?:change\s+nothing|(?:do\s+not|don'?t)\s+change)\b",
        r"\bno\s+(?:scoring|questions?|validation)\b",
        r"\balleen\s+(?:de\s+)?typefouten\b",
        r"\bpassthrough\b",
    ], "semantic": []},
    "SHORT": {"explicit": [
        r"\b(?:keep|make)\s+it\s+(?:quick|short|brief|simple)\b",
        r"\b(?:a\s+)?quick\s+(?:version|draft|pass|look|edit|rewrite|summary|one)\b",
        r"\b(?:quickly|shorter|concise|shorten(?:ed|ing|s)?|korter(?:e)?|asap|haast|(?:even\s+)?snel)\b",
        r"\bshort\s+version\b",
        r"^\s*(?:short|quick)\b(?=[^a-z]*(?:please\b|pls\b|[.!?]*$))",
        r"\b(?:short|quick|kort)\s*(?:(?:please|pls|graag)\s*)?[.!?]*$",
        r"\bcut\s+(?:it|this|them)\s+down\b",
        r"\bminor\s+(?:tweak|change|edit|adjustment)s?\b",
        r"\brough\s+(?:version|draft|pass|outline|cut)\b",
        r"\bhou(?:d)?\s+het\s+(?:snel|kort|brief)\b",
        r"\b(?:snel|kort)(?:e)?\s+(?:versie|draft|samenvatting)\b",
        r"\b(?:short|quick|brief|korte?|snelle?)\s+prompt\b",
    ], "semantic": []},
    "DEEP": {"explicit": [
        r"\b(?:go\s+deep|ga\s+diep|deep\s+dive)\b",
        r"\bthink\s+(?:it|this|that)\s+through\b",
        r"\b(?:thorough(?:ly)?|grondig(?:e)?|comprehensive)\b",
        r"\b(?:is|are|was|were|be|been|'s)\s+complex\b",
        r"^\s*deep\b",
        r"\bdeep\s*[.!?]*$",
        r"\b(?:deep|diepe?)\s+prompt\b",
    ], "semantic": []},
    "REFINE": {"explicit": [
        r"\b(?:refin(?:e|es|ing)|optimis(?:e|es|ed|ing)|optimiz(?:e|es|ed|ing)|verfijn(?:en|de|dt)?)\b",
    ], "semantic": []},
    "TEXT": {"explicit": [r"\b(?:text|prompt)\s+mode\b", r"^\s*text\b"], "semantic": []},
    "IMPROVE": {"explicit": [r"\bimprove\s+mode\b"], "semantic": []},
    "VISUAL": {"explicit": [
        r"\bui\s+(?:concept|design|prompt|mockup|wireframe)\b",
        r"\b(?:landing\s+page|dashboard|interface|screen|mockup|wireframe|website|web\s+app|page)\s+(?:design|concept|prompt|mockup|wireframe)\b",
        r"\bdesign\s+(?:a|an|the|my|our)?\s*[\w-]*\s*(?:dashboard|landing\s+page|interface|screen|app|website|ui|page|mockup|wireframe|concept|prototype)\b",
        r"\b(?:lovable|aura|bolt|v0)\s+(?:" + _UI_WORDS + r")\b",
        r"\b(?:(?:" + _UI_WORDS + r")\s+)?(?:" + _PREPS + r")\s+(?:" + _UI_PLATFORMS + r")\b",
    ], "semantic": []},
    "MAGICPATH": {"explicit": [], "semantic": [
        r"\bmagic\s?path\b",
        r"\b(?:multi-page\s+flow|user\s+journey|pathfinding)\b",
    ]},
    "IMAGE": {"explicit": [
        r"\b" + _ASK + r"\s+(?:an?\s+)?image\s+prompt\b",
        r"^\s*image\b",
        r"\bimage\s*[.!?]*$",
    ], "semantic": [
        r"\bimage\s+prompt\b",
        r"\b(?:" + _IMAGE_WORDS + r")" + _PLURAL + r"\s+(?:of|van)\b",
        r"\b(?:" + _IMAGE_WORDS + r")" + _PLURAL + r"\s*[.!?]*$",
        r"\b(?:" + _IMAGE_PLATFORMS + r")\s+prompt\b",
        r"\b(?:prompt\s+)?(?:" + _PREPS + r")\s+(?:an?\s+|een\s+)?(?:" + _IMAGE_PLATFORMS + r")\b",
        r"^\s*(?:" + _IMAGE_PLATFORMS + r")\s*[.!?]*\s*$",
    ]},
    "VIDEO": {"explicit": [
        r"\b" + _ASK + r"\s+(?:an?\s+)?video\s+prompt\b",
        r"^\s*video\b",
        r"\bvideo\s*[.!?]*$",
    ] + _ANIMATE_PATTERNS, "semantic": [
        r"\bvideo\s+prompt\b",
        r"\b(?:image|foto|afbeelding|picture|pic)\s+(?:to|naar)\s+video\b",
        r"\b(?:" + _VIDEO_WORDS + r")" + _PLURAL + r"\s+(?:of|van)\b",
        r"\b(?:" + _VIDEO_PLATFORMS + r")\s+(?:" + _VIDEO_WORDS + r")" + _PLURAL + r"\b",
        r"\b(?:prompt\s+)?(?:" + _PREPS + r")\s+(?:an?\s+|een\s+)?(?:" + _VIDEO_PLATFORMS + r")\b",
        r"\bmotion[-\w]*\s+(?:clip|video|shot|sequence)\b",
        r"^\s*(?:" + _VIDEO_PLATFORMS + r")\s*[.!?]*\s*$",
    ]},
}

# Questions about the system itself route to the meta intents, in this order,
# each on word boundaries with the same negation check as the wishes.
META_PATTERNS = [
    ("FRAMEWORK", [
        r"\b(?:frameworks?|rcaf|costar|tidd-ec|cidi|crispe|risen)\b",
        r"\b(?:the\s+)?(?:craft|race)\s+(?:method|framework|approach)\b",
    ]),
    ("SCORING", [
        r"\b(?:scor(?:e|es|ed|ing|er|ers)|ratings?|assessments?|evaluat(?:e|es|ed|ing|ion))\b",
        r"\b(?:clear|evoke|visual)\s+(?:score|scoring|gate|rubric)\b",
    ]),
    ("THINKING", [
        r"\b(?:depth\s+thinking|thinking\s+(?:method|framework|process|phases?)|depth\s+(?:framework|method|phases?|energy|flow)|rigou?r|cognitive)\b",
    ]),
    ("INTERACTIVE", [
        r"\b(?:conversation|clarif(?:y|ies|ied|ication)|dialog(?:ue)?|gather|interactive|ask\s+me|questions?\s+first)\b",
    ]),
]

ENERGY = {i: "standard" for i in ("TEXT", "IMPROVE", "REFINE", "FRAMEWORK", "SCORING", "INTERACTIVE", "THINKING")}
ENERGY.update(RAW="raw", SHORT="quick", DEEP="deep", VISUAL="creative", MAGICPATH="creative", IMAGE="creative", VIDEO="creative")
SCORER = {i: "CLEAR" for i in ("TEXT", "IMPROVE", "REFINE", "SHORT", "DEEP")}
SCORER.update(VISUAL="EVOKE", MAGICPATH="EVOKE", IMAGE="VISUAL", VIDEO="VISUAL", RAW=None, FRAMEWORK=None, SCORING=None, INTERACTIVE=None, THINKING=None)

_DOLLAR_WORD_RE = re.compile(r"\$([A-Za-z]{2,})")
_DOLLAR_LETTER_RE = re.compile(r"\$[A-Za-z](?![A-Za-z])")

def normalize_text(text):
    # One pass at the start of routing: drop the $ before a word of two or more
    # letters so $quick reads as quick, remove a $ with one letter whole, leave
    # $49 alone, and read the curly apostrophes phones type as straight ones,
    # before any matching and any negation check.
    text = _DOLLAR_WORD_RE.sub(r"\1", text or "")
    text = _DOLLAR_LETTER_RE.sub("", text)
    return text.replace("‘", "'").replace("’", "'")

# The prompt the user pasted is the thing to improve, never a routing signal:
# its words describe the target AI's task, so "photo" or "clip" inside it must
# not bind Image or Video. Fenced blocks and quoted spans of three or more
# words are removed, and when neither is present, the text after a
# "prompt:" lead-in up to the next blank line is removed instead. A quoted
# span of one or two words is the user naming something, such as a platform,
# so it stays.
_FENCE_RE = re.compile(r"(`{3}|~{3}).*?(?:\1|\Z)", re.S)
_QUOTE_RE = re.compile(r"\"([^\"]*)\"|\u201c([^\u201d]*)\u201d")
_LEAD_IN_RE = re.compile(r"(\bprompt\b(?:\s+is)?\s*:)[^\n]*(?:\n(?![ \t]*\n)[^\n]*)*", re.I)
SOURCE_QUOTE_MIN_WORDS = 3
_QUOTE_CHARS_RE = re.compile(r"[\"\u201c\u201d]")

def strip_source_prompt(text):
    original = text or ""
    own = _FENCE_RE.sub(" ", original)
    own = _QUOTE_RE.sub(lambda m: " " if len((m.group(1) or m.group(2)).split()) >= SOURCE_QUOTE_MIN_WORDS else m.group(0), own)
    if own == original:
        own = _LEAD_IN_RE.sub(lambda m: m.group(1), own)
    return own, own != original

def matching_view(own):
    # Quote marks around a one-word name would sit between the word and the
    # word a pattern expects next to it, so the matching view drops them.
    return _QUOTE_CHARS_RE.sub("", (own or "").lower())

# A negator within two words before a match cancels the wish, but only inside
# its own clause: a comma, full stop, semicolon, colon or line break ends it,
# so "this is not a quick one", "no JSON please" and "geen haast" switch
# nothing on, while "no problem, make it short" is a short wish. Patterns
# that carry their own "no" ("no scoring") start their match at that "no",
# so the check reads the words before the pattern, not inside it.
_NEGATORS = ("not", "no", "never", "none", "without", "geen", "niet", "don't", "doesn't", "didn't", "isn't", "aren't", "wasn't", "weren't", "can't", "cannot", "won't", "wouldn't", "shouldn't", "couldn't")
_NEGATION_RE = re.compile(r"\b(?:" + "|".join(_NEGATORS) + r")\b(?:\s+[\w'-]+){0,2}\s*$")
_CLAUSE_END_RE = re.compile(r"[,.;:!?\n]")

def _negated(view, start):
    return bool(_NEGATION_RE.search(_CLAUSE_END_RE.split(view[:start])[-1]))

# Output format is a separate axis read from plain words, independent of the
# mode. Direction words ("as JSON", "to YAML") and please-forms lock the
# format. A bare format word at the start of the message locks it too.
FORMAT_PATTERNS = [
    r"\b(?:as|in|to|into|als)\s+(json|yaml|markdown)\b",
    r"\b(json|yaml|markdown)\s+(?:please|pls|format)\b",
    r"^\s*(json|yaml|markdown)\b",
]

# Wishes on the energy axis pull against each other (quick and thorough), so
# two of them take the normal default instead of a question. Wishes for really
# different deliverables (image and video) keep the asking behavior.
ENERGY_INTENTS = ("RAW", "SHORT", "DEEP")
MEDIUM_FAMILY = {"VISUAL": "ui", "MAGICPATH": "ui", "IMAGE": "image", "VIDEO": "video"}

_PROMPT_WORD_RE = re.compile(r"\bprompt\b")
_IMPROVE_VERB_RE = re.compile(
    r"\b(?:improve|improves|improved|enhance|enhances|verbeter|verbeteren"
    r"|make\s+(?:this|it|that|them)\s+better|make\s+better)\b"
)
_TASK_RE = re.compile(
    r"\b(?:something\s+(?:that|to)"
    r"|(?:i|we)\s+(?:need|want)"
    r"|(?:can|could|would)\s+(?:you|u)\s+(?:write|make|create|build|draft|generate)"
    r"|(?:write|make|create|build|draft|generate|give)\s+me\s+(?:a|an|something|the)"
    r"|help\s+me\s+(?:write|create|make|build|draft))\b"
)
# A named work product without the word prompt ("an ad about ...", "a poem
# about ...", "een advertentie voor ...") is a request this system turns into
# a prompt, so it takes the default and no question.
_WORK_PRODUCT_RE = re.compile(
    r"\b(?:ad|advertisement|poem|slogan|tagline|story|blog|article|email|e-mail|newsletter"
    r"|speech|essay|summary|description|caption|letter|pitch|proposal|song"
    r"|advertentie|gedicht|verhaal|artikel|nieuwsbrief|toespraak|samenvatting"
    r"|beschrijving|onderschrift|brief|voorstel|recensie|handleiding)\b"
)

def collect_wishes(view):
    fired = {}
    spans = [m.span() for p in _ANIMATE_PATTERNS for m in re.finditer(p, view)]
    for intent, tags in WISH_PATTERNS.items():
        for tag, patterns in tags.items():
            if any(not _negated(view, m.start()) and not (intent == "IMAGE" and any(a <= m.start() < b for a, b in spans)) for p in patterns for m in re.finditer(p, view)):
                fired.setdefault(intent, set()).add(tag)
    return fired

def _best_source(tags):
    return "explicit" if "explicit" in tags else "semantic"

def detect_meta(view):
    for intent, patterns in META_PATTERNS:
        if any(not _negated(view, m.start()) for p in patterns for m in re.finditer(p, view)):
            return intent
    return None

def detect_format(view):
    # The first non-negated match in text order wins, so "convert this JSON
    # prompt to YAML" locks YAML and "no JSON please" locks nothing.
    found = [(m.start(), m.group(1)) for p in FORMAT_PATTERNS for m in re.finditer(p, view) if not _negated(view, m.start())]
    if not found:
        return "markdown", False
    return min(found, key=lambda item: item[0])[1], True

def detect_intent(view, has_source):
    # Only the user's own words route, with the pasted prompt removed. Wishes
    # resolve before questions about the system, which resolve before general
    # prompt work. Raw wins over every other wish because it asks for no
    # enhancement at all. A medium wish wins over an energy wish because it
    # names the deliverable. Two energy wishes pull against each other and
    # take the normal default. Two wishes for really different deliverables
    # keep the asking behavior.
    fired = collect_wishes(view)
    energy = [i for i in ENERGY_INTENTS if i in fired]
    medium = [i for i in MEDIUM_FAMILY if i in fired]
    conflict = len(energy) > 1
    if "RAW" in fired and not conflict:
        return "RAW", _best_source(fired["RAW"])
    if len({MEDIUM_FAMILY[i] for i in medium}) > 1:
        return "INTERACTIVE", "fallback"
    if medium:
        pick = "MAGICPATH" if "MAGICPATH" in medium else medium[0]
        return pick, _best_source(fired[pick])
    # Then REFINE, a single energy wish, and the TEXT/IMPROVE wishes, in that order.
    for i in ("REFINE",) + (() if conflict else tuple(energy)) + ("TEXT", "IMPROVE"):
        if i in fired:
            return i, _best_source(fired[i])
    meta = detect_meta(view)
    if meta:
        return meta, "semantic"
    if _PROMPT_WORD_RE.search(view):
        return "TEXT", "semantic"
    if _IMPROVE_VERB_RE.search(view) or has_source:
        return "IMPROVE", "semantic"
    if _TASK_RE.search(view) or _WORK_PRODUCT_RE.search(view):
        return "TEXT", "semantic"
    if conflict:
        return "TEXT", "semantic"
    return "INTERACTIVE", "fallback"

def route_request(user_request):
    # The pipeline order: normalize, set the pasted prompt aside, read the
    # matching view, then detect intent and format. The bound intent's resource
    # lane loads per the Resource Domains prose; the executable contract
    # (benchmark/router/route_contract.py) discovers the live inventory and
    # guards every path at load time.
    own, has_source = strip_source_prompt(normalize_text(user_request))
    view = matching_view(own)
    intent, source = detect_intent(view, has_source)
    fmt, _ = detect_format(view)
    return {"intent": intent, "energy": ENERGY[intent], "scorer": SCORER[intent], "format": fmt, "source": source, "needs_disambiguation": intent == "INTERACTIVE"}
```
