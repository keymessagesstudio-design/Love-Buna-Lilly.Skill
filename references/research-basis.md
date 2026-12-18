# Love Buna Lilly (ENLOOP) research basis

Historical design notes from versions 3–5, retained for provenance. The version 6 workflow is in SKILL.md.
Earlier move counts, trace formats and release rules below are historical. Recheck a paper before citing it.
The new depth routing and state handling are design proposals subject to behavioral evaluation.

## Core beliefs (each research-traceable — see Research basis)

1. **Enhancement = information density and killed ambiguity, NOT length.** Shorter well-structured
   prompts routinely beat longer detailed ones. Golden rule: if a colleague with minimal context
   would be confused, so will the model.
2. **Techniques are task-dependent in research — this skill applies all 8 anyway (a deliberate
   design choice, not a research finding).** The findings govern *how* each move is instantiated, never *whether*.
3. **Format is not cosmetic.** Meaning-preserving format changes swing accuracy up to 76 points
   few-shot and ~40% on generation tasks.
4. **Examples are the strongest steering tool** — and double-edged: models copy example *details*,
   including unwanted ones. Curate, never dump.
5. **Modern models reason natively.** General instructions beat hand-written step lists.
6. **Verification is cheap accuracy — self-verification is not free.** A closing self-check catches
   real errors, and a generator grading its own work systematically over-rewards its confident
   mistakes. The split, not the check, is what buys reliability.
7. **A loop with no stop rule is a cost incident.** Iteration caps, no-progress halts, and an
   escalation path are required, not optional hardening.

## Research basis (all real — never cite beyond this list without verifying)

**Loop engineering**

- Addy Osmani — *Loop Engineering* (addyosmani.com, 7 June 2026; reposted O'Reilly Radar, 22 June
  2026). Named the practice. Five primitives — automations, worktrees, skills, plugins/connectors,
  subagents — plus a sixth element, external state on disk, because the model forgets between runs
  and the repo does not. Sources the Steinberger and Cherny quotes. Also the source of three
  standing warnings: verification stays with the human, comprehension debt grows faster as the loop
  gets smoother, and cognitive surrender is the same action as good loop design with the opposite
  intent.
- Peter Steinberger (X, June 2026) — stop prompting coding agents, design the loops that prompt
  them. Boris Cherny, head of Claude Code at Anthropic (June 2026) — no longer prompts Claude; runs
  loops that prompt Claude and decide what to do.
- Claude Code `/loop` (re-run on a cadence) and `/goal` (run until a written condition holds, with a
  separate small model judging completion after each turn) — the maker/checker split applied to the
  stop condition itself. Codex ships the equivalent.
- Abstract loop anatomy in circulation after Osmani's piece — trigger, goal, actions, verification,
  memory — the tool-independent restatement of the same shape.
- Field critique, June–July 2026 — a stopping condition is not a success condition; loops exit
  cleanly having fixed nothing; runaway token cost is the main production failure, controlled by
  iteration caps, budget caps, agent-evaluable success conditions, and an escalation path; premature
  exit and repeat-the-same-failed-action are the two commonest loop pathologies.
- *Recursive Self-Improvement in AI* (arXiv:2607.07663) — the self-confirming loop: when generator
  and evaluator share weights, confidence-coupled rewards over-reward exactly the high-confidence
  mistakes. The mechanism behind "split the maker from the checker".

**Prompt mechanics**

- Anthropic — *Prompting best practices* (platform.claude.com, accessed 2026-07): clear and direct;
  add motivation; curated examples in `<example>` tags; XML structure; long-context data-top /
  query-bottom (~30% gain) plus quote-grounding; positive over negative instructions; general
  reasoning over prescriptive steps; self-check before finishing; avoid over-engineering.
- Schulhoff et al. (2024). *The Prompt Report* (arXiv:2406.06608) — 58-technique taxonomy; few-shot
  2–5; technique–task matching over universal stacking.
- Sclar et al. (2024). *Quantifying Language Models' Sensitivity to Spurious Features in Prompt
  Design* (arXiv:2310.11324) — format changes swing few-shot accuracy up to 76 points.
- *Does Prompt Formatting Have Any Impact on LLM Performance?* (arXiv:2411.10541) — ~40% variance
  across templates on generation tasks.
- Zheng et al. (2024). *When "A Helpful Assistant" Is Not Really Helpful* (arXiv:2311.10054) —
  personas don't improve factual accuracy.
- Sprague et al. (2024). *To CoT or not to CoT?* (arXiv:2409.12183) — CoT gains concentrate in
  math, symbolic, and logic tasks.
- Wei et al. (2022) *Chain-of-Thought Prompting* (NeurIPS); Kojima et al. (2022) *Zero-Shot
  Reasoners* — CoT foundations.
- Wang et al. (2023). *Self-Consistency Improves Chain of Thought Reasoning* (arXiv:2203.11171).
- Lu et al. (2022). *Fantastically Ordered Prompts* — few-shot example order sensitivity.
- *DETAIL Matters* (arXiv:2512.02246) — specificity helps procedural tasks, over-constrains
  creative ones.
- Brown et al. (2020). *Language Models are Few-Shot Learners*.

## Refresh — 2026-09-23 (each item checked by search on this date)

**Skill format and authoring**
- Agent Skills specification (agentskills.io; mirrored in Microsoft Learn's Agent Skills page): description up to
  1,024 characters with task keywords; optional `metadata` map; keep SKILL.md under 500 lines and move reference
  material to separate files. → the v4 split and the version field.
- Agent Skills was released as an open standard in December 2025 and is read by Claude Code, OpenAI Codex, GitHub
  Copilot and others (skale-skills best-practices compilation, June 2026). → the protocol is tool-agnostic.
- Authoring checklists (noqta.tn, *Production-grade agent skills*, 2026): descriptions name concrete triggers; no
  time-sensitive information in the core file. → explicit triggers; dated research moved here.
- skill-creator (Anthropic example skill): Claude tends to under-trigger skills, so descriptions should be specific
  and a little pushy; simple one-step queries may not trigger any skill. → the always-on core as a second layer.

**Claude Code loop primitives**
- `/goal` (code.claude.com/docs/en/goal): requires v2.1.139+; wraps a session-scoped prompt-based Stop hook; after
  each turn a small fast model (Haiku by default) returns yes/no with a reason; it calls no tools and judges only the
  transcript. → OUT-LOOP Kit A; the proof must be printed.
- Hooks reference (docs.anthropic.com, claude-code/hooks, localized copies): UserPromptSubmit
  `hookSpecificOutput.additionalContext` is added to context when the prompt is not blocked; Stop
  `decision: "block"` prevents stopping and needs a `reason`. → Kit D; the always-on hook option.
- Stop hooks should check `stop_hook_active` to avoid infinite loops (hookshot Go package docs). → the gate's cap.
- anthropics/claude-code issue #49063 (2026): UserPromptSubmit `additionalContext` reported not reaching the model
  in the VS Code extension while working in the CLI. → CLAUDE.md preferred for the always-on core.
- Plugins bundle skills, subagents, hooks and MCP servers; marketplaces are git repositories added with
  `/plugin marketplace add` (morphllm.com guide, June 2026; Cowork plugin component schemas). → enloop-checker.

**Loop engineering after v3**
- LangChain, *The Art of Loop Engineering* (Sydney Runkle, 16 June 2026): four stacked loops — agent, verification,
  event-driven, hill-climbing — with human touchpoints at every level. → the trace line and the evals kit.
- AppScale, *Loop Engineering for AI Agents* (July 2026): four brakes — step caps, budgets, no-progress detection,
  completion checks. → the explicit budget brake.
- explainx.ai update (18 July 2026): graph engineering — loops program one agent, graphs program multi-agent
  structure. Not adopted in 4.0; a watch item for parallel checkers.

**Thai counting**
- PyThaiNLP `word_tokenize`, engines newmm and longest: "ตัดคลิปแรกให้จบใน 20 นาที" → 8 tokens
  (ตัด/คลิป/แรก/ให้/จบ/ใน/20/นาที). v3's Example 1 printed 7. → the counting-method rule and scripts/count.py.

## Refresh — 2026-10-05 → v4.1 (each item checked by search on this date)

Every item below was tested on models older than the ones this skill now runs on, and none of it was
tested on ENLOOP itself. Treat each rule as a hypothesis the repository evals still have to confirm.

**Specification**
- Laban et al. (2025). *LLMs Get Lost In Multi-Turn Conversation* (arXiv:2505.06120; ICLR 2026).
  The same instruction delivered in pieces across turns scores far lower than delivered whole (an
  average 39% drop over six generation tasks, 200,000+ simulated conversations); the loss is mostly
  unreliability, and models that take a wrong turn early do not recover.
  → L5: a follow-up that changes a requirement rebuilds the block with every live ต้อง item; after
  two corrections, offer a consolidated -EX prompt for a fresh chat.
- Yang et al. (2025/2026). *What Prompts Don't Say* (arXiv:2505.13360; Findings of ACL 2026).
  Models guess unstated requirements about 41% of the time, underspecified prompts are twice as
  likely to regress when the model or prompt changes, and specifying every requirement does not
  reliably help because requirements compete.
  → Criteria need a source; conflicting ต้อง items are settled before pass 1; blocklist 11.
- Jaroslawicz et al. (2025). *How Many Instructions Can LLMs Follow at Once?* (arXiv:2507.11538;
  IFScale). Adherence falls as instruction count rises, with a bias toward earlier instructions.
  → ต้อง items lead the block in priority order; the 3–6 guideline stays.

**Checking**
- Kamoi et al. (2024). *When Can LLMs Actually Correct Their Own Mistakes?* (TACL; arXiv:2406.01297).
  No general evidence that feedback from a prompted LLM on its own answer fixes it; self-correction
  works where reliable external feedback exists.
  → Tool-checkable criteria first; a fix pass needs something to point at; self-only items are
  disclosed in the close.
- Panickssery, Bowman & Feng (2024). *LLM Evaluators Recognize and Favor Their Own Generations*
  (NeurIPS 2024; arXiv:2404.13076). Evaluators score their own output higher than humans do, in
  proportion to how well they recognise it.
  → Second source for the checker order, alongside arXiv:2607.07663.

**Moves**
- Meincke, Mollick, Mollick & Shapiro, Wharton Generative AI Labs — *Prompting Science Reports*:
  Report 2, *The Decreasing Value of Chain of Thought* (arXiv:2506.07142): small average gains and
  more variance on non-reasoning models, marginal gains at 20–80% more time on reasoning models.
  Report 3, *I'll pay you or I'll kill you* (arXiv:2508.00614): tips and threats do not help overall.
  Report 4, *Playing Pretend: Expert Personas Don't Improve Factual Accuracy* (Dec 2025).
  → Move 6 wording; blocklist 3; move 8 routing.
- Hu, Rostami & Thomason (2026). *Expert Personas Improve LLM Alignment but Damage Accuracy*
  (arXiv:2603.18507). Personas help tone, format and safety behaviour and hurt knowledge retrieval
  (MMLU 68.0% with expert personas against 71.6% without); longer personas amplify both effects.
  → Move 8: persona for voice work, reader-and-standard for facts, numbers, code and logic.
- Zhang et al. (2025). *Verbalized Sampling* (arXiv:2510.01171; ICML 2026). Asking for a set of
  responses with their probabilities raised creative-writing diversity 1.6–2.1x over direct
  prompting. → DIVERGE drafts the set as a tagged spread. Adapted, not copied: ENLOOP uses three
  typicality tags instead of numeric probabilities, which is untested.
- Leviathan, Kalman & Matias (2025). *Prompt Repetition Improves Non-Reasoning LLMs*
  (arXiv:2512.14982). Repeating the prompt won 47 of 70 tests with no losses when reasoning was
  off; neutral to slightly positive with reasoning on.
  → Move 7: -EX and OUT-LOOP prompts end by restating the task and the ต้อง items. Adapted: a
  restatement of the key lines, not the paper's whole-prompt duplication.

**Looked at, not adopted in 4.1**
- Dropping the "all 8 moves always" rule. The Prompt Report and Wharton Report 1 both say technique
  value is task-dependent; 4.1 answers that inside the moves (6 and 8 now route by task and model)
  and keeps the fixed field count as the reviewability choice it always was.
- Automatic prompt optimisers. Yang et al. found standard optimisers gave little benefit against
  underspecification; nothing here justifies adding one to a chat-turn skill.

## Refresh — 2026-12-09 → v5.3 (each item checked by search on this date; abstracts only)

**Why Step 3 grades before it fixes (first-principles restatement)**
A fix pass can only repair what something has pointed at. Without a pointer, "revise" is resampling and
usually changes little; with a specific, per-criterion pointer, revision converges. So the grading step
exists to *manufacture the pointer*: a quoted span, the criterion it fails, and the change to make. The
grade is the input of the fix, not a report card.

- Lee, Kim, Lee, Moon, Hwang, Kim, Neubig, Welleck & Choi. *RefineBench: Evaluating Refinement
  Capability of Language Models via Checklists* (arXiv:2511.22173; ICLR 2026). 1,000 problems, 11
  domains. Self-refinement without feedback barely moves scores (Gemini 2.5 Pro +1.8 points,
  DeepSeek-R1 −0.1); with targeted natural-language feedback, proprietary and >70B open-weight models
  reach near-perfect within five turns.
  → The fix line `"[span]" ตก [criterion] → ทำ [change]` is the targeted feedback; a bare "improve it"
  is not allowed. Confirms Kamoi et al. (2024) above.

**Why every criterion starts as ตก**
- Pombal, Rei & Martins. *Self-Preference Bias in Rubric-Based Evaluation of Large Language Models*
  (arXiv:2604.06996, 2026). Even on objective, programmatically checkable rubrics, judges can be over
  50% more likely to wrongly mark a failed criterion as satisfied when the output is their own;
  negative rubrics and subjective topics are most affected; ensembling judges reduces but does not
  remove the bias.
  → "Fail until proven": the default verdict is ตก, a pass needs a quote or a tool result.
- Yang, Hu, Qiu, Deng, Jiao & Zhou. *Quantifying and Mitigating Self-Preference Bias of LLM Judges*
  (arXiv:2604.22891, 2026). Breaking a holistic judgment into simpler sub-judgments cut self-preference
  bias by 31.5% on average.
  → Split each criterion into atomic yes/no sub-checks, graded one at a time.
- Hong et al. *From Rubrics to Reliable Scores* (Rulers; arXiv:2601.08654, 2026). Locked specification,
  checklist decisions with evidence, and extractive quote verification.
  → A quoted span must appear word for word in the answer.

Not yet adopted (candidates for a later release): Thought-ICS first-error localization
(arXiv:2602.02416; ICML 2026); retrieval before rubric writing (RubricRAG, arXiv:2603.20882).
All of the above were tested on benchmarks, not on this skill; the evals still have to confirm them.
