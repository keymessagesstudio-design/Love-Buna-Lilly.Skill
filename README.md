![Buna and Lilly](assets/cover.jpg)

# Love Buna Lilly 6.0

A Claude skill for turning requests into checkable work. It verifies the spec against the original brief,
checks the actual deliverable, and repairs only supported failures, with a two-pass cap.
It uses the user's language and defaults to Thai. Named after Buna and Lilly, formerly ENLOOP.

[ภาษาไทย](README.th.md) · [Examples](references/examples.md) · [Changelog](CHANGELOG.md)

## Install

**Claude web or desktop** — upload `love-buna-lilly-6.0.0.zip` under Customize → Skills.
The archive has one folder, `love-buna-lilly/`, with `SKILL.md` directly inside.
Enable one version per workflow. See the [Claude help guide](https://support.claude.com/en/articles/12512198-use-skills-in-claude).

**Claude Code** — extract the archive into `~/.claude/skills/` or your project's `.claude/skills/`.
Check for `love-buna-lilly/SKILL.md` and try `/love-buna-lilly`.
For the legacy `/enloop` command name, use `enloop` as the directory name for that same local installation
while retaining the frontmatter name. Check the [command naming rules](https://code.claude.com/docs/en/skills#how-a-skill-gets-its-command-name).
The chat prefix `enloop:` still works as an invocation cue.

## Choose the depth or let the skill choose

| Flag | Fits | Reply |
|---|---|---|
| `-quick` | Simple copy, translation, one name, a short calculation | Direct answer without a menu |
| `-standard` | Substantive business work with choices left | Work, relevant caveats, three actionable choices |
| `-deep` | Strategy or a complex decision | Three-line brief, work, caveats, all twelve principles |

- `-ex` returns one fenced prompt without executing it. Say “run it” to run the pending prompt.
- `-audit` starts with a verdict and evidence. A review-only request produces no replacement copy.
- `-out` designs a recurring workflow with a runnable prompt and installation kit. It does not deploy by default.
- Exact formats, such as raw JSON, suppress unsolicited framing. A hold pauses the selected action.
- The compact menu keeps [the original principle IDs](references/next-moves.md). Pick a visible ID, several IDs or ⭐.
  “Show all 12” expands the choices without doing the work. The star follows the current obstacle.
- Later changes replace only affected requirements. State is scoped to the current conversation or an authorized project record.

## Develop from source

Use Python 3.10+ in a project environment. PyThaiNLP supplies newmm for Thai word limits.
Unverified counts cannot satisfy a required check. Most writing tasks need no local packages.

```text
python -m pip install -r requirements-dev.txt
python scripts/release_check.py . --zip dist/love-buna-lilly-6.0.0.zip
python scripts/release_check.py . --outputs evals/outputs
```

The first release command runs offline tests and packages runtime files only.
The second also requires saved replies for every case. It makes no model calls.
Both commands currently stop because the 6.0 test files are not in this repository yet.
No 6.0 evaluation results are published. The [latest published results](evals/results-2026-12-09.md) cover 5.2.1.
Sibling skills can check for protocol drift with `python scripts/sync_protocol.py --source SKILL.md --target PATH --check`.
Review changes before replacing a sibling's embedded block.

[MIT](LICENSE) · Independent project, not affiliated with Anthropic.
