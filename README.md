# Skills Collection

Personal collection of AI coding skills. Skills are classified by directory under `skills/`.

Skills management is maintained in Loom. This repository contains active skill
content and necessary documentation only. The old Manager applications and
launchers have been removed; see [the retirement record](docs/skills-manager-migration.md).
Old Manager data import and rollback are outside the current scope.

## Project Structure

```text
.
├── docs/             # Authoring, migration and optional workflow references
└── skills/
    ├── auto/         # in-english, skill-smith
    ├── cron/         # daily-til, daily-trending, hourly-progress, weekly-retro
    └── manual/
        ├── design/   # inline-command-palette-minimum, ui-mockup-prompt-brief
        ├── growth/   # engineering, income-asset-validation, personal-coach
        ├── plan/     # create
        ├── review/   # agent-preflight-script-test, agent-release-gate,
        │             # error-boundary, handoff-receipt, interrupted-run-closeout
        └── tool/     # debug-loom, openclaw, ref, workspace-artifacts
```


The 2026-10-28 usability pass leaves **19 active skills**; the 2026-10-30
closeout-practice extraction adds `interrupted-run-closeout` (**20 active
skills**). Three overlapping
entries are merged into existing workflows, two generic writing/verification
entries become optional documentation, and the unreliable personal-profile
pipeline is disabled. Historical sources are recoverable from Git commit
`1d23902`; the root archives and quality tooling have been removed. See the [October migration and usability report](docs/skills-consolidation-2026-10-28.md)
and the [earlier consolidation](docs/skills-consolidation-2026-10-15.md).

## Choose a skill by outcome

The current collection has **21 skills** across three categories. The
[comparison of other skill libraries](docs/research/README.md) describes
the earlier 20-skill snapshot. See the [consolidation plan](docs/plans/2026-12-12-skill-consolidation.md)
for the current routing decisions.

| If you need to… | Choose | Boundary |
| --- | --- | --- |
| Get English coaching or correct a skill | [in-english](skills/auto/in-english/SKILL.md) for language help, [skill-smith](skills/auto/skill-smith/SKILL.md) for a skill fix | Coaching respects opt-outs. A skill fix applies to an existing package. |
| Record or search what you learned | [daily-til](skills/cron/daily-til/SKILL.md) | Personal journal. Use [daily-trending](skills/cron/daily-trending/SKILL.md) for outside news. |
| Find repeated problems in the week's engineering work | [weekly-retro](skills/cron/weekly-retro/SKILL.md) | Turn evidence into experiments. A project status update can be answered directly. |
| Decide what to practise or start a drill | [personal-coach](skills/manual/growth/personal-coach/SKILL.md) for a plan, [engineering](skills/manual/growth/engineering/SKILL.md) for guided practice | Routine implementation needs neither. |
| Study implementations locally or plan a change | [ref](skills/manual/tool/ref/SKILL.md) for a reference pack, [create](skills/manual/plan/create/SKILL.md) to write or assess a plan | A comparison report alone needs no checkout. Reviewing a plan leaves it intact. |
| Design or implement a UI change | [ui-mockup-prompt-brief](skills/manual/design/ui-mockup-prompt-brief/SKILL.md) for a visual brief, [inline-command-palette-minimum](skills/manual/design/inline-command-palette-minimum/SKILL.md) for inline search commands | A brief alone does not change the UI. |
| Test demand for an offer | [income-asset-validation](skills/manual/growth/income-asset-validation/SKILL.md) | Publishing and outreach require authorization. |
| Review how callers handle failures | [error-boundary](skills/manual/review/error-boundary/SKILL.md) | Trace a concrete failure from dependency to public response. |
| Improve local development or inspect a gateway | [debug-loom](skills/manual/tool/debug-loom/SKILL.md) for launch scripts, [openclaw](skills/manual/tool/openclaw/SKILL.md) for gateway operations | Diagnosis alone does not authorize service changes. |
| Check readiness or improve preflight tests | [agent-release-gate](skills/manual/review/agent-release-gate/SKILL.md) for a verdict, [agent-preflight-script-test](skills/manual/review/agent-preflight-script-test/SKILL.md) for fixtures | A release review grants no deployment authority. |
| Continue a scheduled task or pass work to someone else | [hourly-progress](skills/cron/hourly-progress/SKILL.md) for a scheduled slice, [handoff-receipt](skills/manual/review/handoff-receipt/SKILL.md) for a record | A handoff alone authorizes no commits. |
| Resolve leftovers | [interrupted-run-closeout](skills/manual/review/interrupted-run-closeout/SKILL.md) for abandoned work, [workspace-artifacts](skills/manual/tool/workspace-artifacts/SKILL.md) for disposable outputs | Verify ownership before adoption. Disk cleanup starts with a read-only preview. |

## Skill Categories

Category comes from the directory path, not `skill.yaml`:

| Category | Meaning | Typical examples |
|----------|---------|------------------|
| `skills/auto/<skill>` | Auto-injected via `inject.md`; activates always-on or on noticed conditions | `in-english`, `skill-smith` |
| `skills/cron/<skill>` | External scheduling, with on-demand modes where defined | `daily-til`, `daily-trending`, `weekly-retro` |
| `skills/manual/<group>/<skill>` | Only runs when explicitly selected or invoked via its full skill id, e.g. `/ng-plan-create` | most task skills |

Behavior:

- `auto` skills are auto-injected by the Loom CLI when they provide `inject.md` (writes into `~/.claude/CLAUDE.md` / `~/.codex/AGENTS.md`)
- `cron` skills use external triggers such as `/cron`, `launchd`, or system `cron`.
  They are installed without auto-injection. `daily-til`, `daily-trending` and
  `weekly-retro` also accept direct requests. `hourly-progress` is scheduled.
- `manual` skills are the ones exposed by Loom’s `ng` entrypoint and `--with-slash-commands`
- manual subgroup comes from the second directory level under `skills/manual/`

Manual skills are explicit-only in Codex: each one carries
`agents/openai.yaml` with `policy.allow_implicit_invocation: false`. Invoke them
with `$skill-id` or a generated slash-command wrapper. Auto skills may be
injected only when they provide `inject.md`; Loom CLI `doctor` reports stale
or malformed managed blocks. It checks the installed version: an unchanged copy
can remain healthy while its source has updates. Read `update_available` and
`source_available` from status/doctor JSON to distinguish updates and missing
sources; do not use the doctor exit code as an update detector.

> Note: the `global/` category was deprecated and merged into `auto/`. The script still recognizes `global` for backward compatibility, but new skills should use `auto/`.

Recommended manual subdirectories:

- `plan` for planning, mapping, and decomposition skills
- `review` for review, critique, and safe-change skills
- `growth` for practice, coaching, and retrospectives
- `tool` for local tools and service operations
- `meta` for skill-authoring or self-profile skills

## Installation

### Supported Tools

| Tool | Global | Project |
|------|--------|---------|
| Codex | `~/.codex/skills` | `{project}/.codex/skills` |
| ChatGPT (alias to Codex) | `~/.codex/skills` | `{project}/.codex/skills` |
| Claude Code | `~/.claude/skills` | `{project}/.claude/skills` |
| Amp | `~/.agents/skills` | `{project}/.agents/skills` |

### Loom management entrypoint

Use the Loom application or its bundled CLI for new/v2-managed installations.
Run the following from this content repository. Point the variable at the installed
binary (or an explicitly built Loom binary); authoring does not require a Loom source checkout.
Existing v1/TSV installations remain protected; Loom does not adopt old Manager data.
Use a fresh target for new managed installations. The scope and retired entrypoints are in
[the migration record](docs/skills-manager-migration.md).

```bash
LOOM_SKILLS_CLI="/Applications/Loom.app/Contents/MacOS/loom-skills"
```

### Interactive TUI (recommended)

Requires [fzf](https://github.com/junegunn/fzf).

```bash
"$LOOM_SKILLS_CLI" tui --skills-root "$PWD/skills"
# Or allow auto-install via Homebrew when fzf is missing
"$LOOM_SKILLS_CLI" tui --skills-root "$PWD/skills" --auto-install-fzf
```

TUI flow:

1. Enter a unified control panel (persistent, does not exit after one action)
2. Adjust: `action`, `target`, `policy`, `skills`
3. Select `execute now`, review the saved plan, then choose `Apply reviewed changes`
4. After execution, stay in the panel for further operations
5. Select `quit` to exit

Use `preview selected skills` to read `SKILL.md` without executing it. Install starts with all matching skills selected; cancel/back never applies a preview.

### CLI

```bash
# List supported tools
"$LOOM_SKILLS_CLI" tools --skills-root "$PWD/skills"

# List available skills
"$LOOM_SKILLS_CLI" list --skills-root "$PWD/skills"

# List only manual skills
"$LOOM_SKILLS_CLI" list --skills-root "$PWD/skills" --category manual

# Install to Claude Code global skills
"$LOOM_SKILLS_CLI" install --skills-root "$PWD/skills" --tool claude --scope global \
  error-boundary personal-coach

# Install to project-level
"$LOOM_SKILLS_CLI" install --skills-root "$PWD/skills" --tool codex --scope project --project-root .

# Uninstall
"$LOOM_SKILLS_CLI" uninstall --skills-root "$PWD/skills" --tool claude --scope global error-boundary

# Check status
"$LOOM_SKILLS_CLI" status --skills-root "$PWD/skills" --tool claude --scope global
```

Options:

- `--tool NAME` — codex | chatgpt | claude | amp | custom (default: codex)
- `--scope SCOPE` — global | project (default: global)
- `--mode MODE` — symlink | copy (default: symlink)
- `--auto-install-fzf` — allow `tui` to install fzf via Homebrew when missing
- `--force` — explicitly replace verified managed installations; unowned content and user-modified uninstalls remain protected
- `--with-slash-commands` — also install slash command wrappers for manual skills using the skill id
- `--json` — JSON output

### Slash Commands

`--with-slash-commands` writes one wrapper file per `manual` skill into the
agent's slash command directory, so you can trigger the skill by typing
the skill id, for example `/ng-plan-create` or `/ng-tool-ref`, in the chat:

| Tool | Global | Project |
|------|--------|---------|
| Claude Code | `~/.claude/commands/<skill-id>.md` | `{project}/.claude/commands/<skill-id>.md` |
| Codex / ChatGPT | `~/.codex/prompts/<skill-id>.md` | `{project}/.codex/prompts/<skill-id>.md` |

Loom records wrapper ownership and fingerprints in the installation manifest.
Unowned files and user edits are preserved even when replacement is requested.
Shared instruction blocks remain while another verified installation needs them.
Legacy wrappers and v1 manifests are adopted only through explicit migration.

Notes:

- `global` skills are best installed in `global` scope so every agent can see them.
- `global` and `auto` categories may inject extra instructions into `AGENTS.md` / `CLAUDE.md`.
- `global` scope is usually more convenient because you don't need to reinstall in each project.

### Manual Entry Point

`manual` skills now have a dedicated helper. It groups skills by their directory under `skills/manual/`:

```bash
# Show the category plan
"$LOOM_SKILLS_CLI" ng --skills-root "$PWD/skills" plan

# List manual skills
"$LOOM_SKILLS_CLI" ng --skills-root "$PWD/skills" list

# Pick a manual skill interactively (fzf if installed)
"$LOOM_SKILLS_CLI" ng --skills-root "$PWD/skills"

# Show how to trigger one specific skill
"$LOOM_SKILLS_CLI" ng --skills-root "$PWD/skills" error-boundary
```

## Creating a New Skill

```bash
mkdir -p skills/manual/plan/my-skill/agents
cat > skills/manual/plan/my-skill/SKILL.md << 'EOF'
---
name: ng-plan-my-skill
description: Use when [specific trigger conditions]
---

# My Skill

## Overview
What this skill is for.

## When to Use
- Trigger 1
- Trigger 2

## Steps
1. Do X
2. Do Y
EOF
```

Suggested `skills/manual/plan/my-skill/skill.yaml`:

```yaml
id: ng-plan-my-skill
version: 1.0.0
title: My Skill
summary: Use when [specific trigger conditions]
kind: prompt_only
tags:
  - planning
triggers:
  keywords:
    - implementation plan
compatibility:
  tools:
    - codex
```

Manual skills also need `agents/openai.yaml`:

```yaml
policy:
  allow_implicit_invocation: false
```

Before publishing or committing a skill, check that metadata has non-empty `id`,
`version`, `title`, `summary`, `kind`, `tags`, `triggers.keywords`, and
`compatibility.tools`. Keep frontmatter `name` equal to the catalog ID, use a
semantic version, and preserve manual invocation policy.

Verify local links throughout the package, including conditional references.
Resources needed at runtime must travel with the skill when installed by copy.
Run a skill's own helper checks when its scripts change. Use `git diff --check`
for whitespace only; it does not verify links or behavior.

See [skill authoring guidance](docs/skill-authoring.md) for verification and routing
examples. Root-level scripts, tests and archives were removed on 2026-10-28;
there is no repository-wide quality runner to invoke. Skill-owned `scripts/`
directories remain part of the packages that actually use them.

## Local installations and history

`.agents/` and `skills-lock.json` describe the retained project installation.
Local reference clones, snapshots, uploads, Claude settings and old work logs
have been cleaned from this checkout. Repository research remains in
[reference notes](docs/ref.md), including the last local clone revisions.

The active packages live under `skills/`. Earlier sources and validation tools
can be inspected in commit `1d23902` without restoring their directories. See the
[October consolidation record](docs/skills-consolidation-2026-10-28.md).
