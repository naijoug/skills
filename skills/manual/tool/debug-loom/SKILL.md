---
name: ng-tool-debug-loom
description: Create or improve reusable local debugging launchers, service modes, logs and diagnostics for one or more services.
---

# Debug Loom

Use for repeatable local development workflows. Run an existing command, fix an
isolated bug or handle deployment directly when that is all the user needs.

Read the project instructions, package commands, existing scripts and environment
examples. Identify service entry points, ports, health checks and log paths.
Select the smallest scope that satisfies the request.

## Choose the launch surface

| Request | Implementation and checks |
| --- | --- |
| Just frontend and backend scripts | Follow [paired launchers](references/frontend-backend-launchers.md). Align proxy settings, test the requested modes and verify port ownership. Stop at those scripts. |
| A reusable per-service script | Follow [debug.sh patterns](references/debug-sh-patterns.md). Preserve project conventions and check the supported help and mode interfaces. |
| Start and manage multiple services together | Use the [orchestrator design](references/debug-loom-design.md). Reuse existing service scripts where possible and verify the lifecycle below. |
| Diagnose logs or improve health checks | Apply [doctor rules](references/doctor-rules.md) to the active profile. Separate actionable errors from noise and verify any requested fix with a scoped restart and retest. |

For orchestration, map each service to its supported launch modes. Use `default`
when plain `./debug.sh` works and `skip` to leave a service stopped. A profile
saves one choice per service. Keep logs and state in `.var/debug-loom/current/`.
Expose `start`, `stop`, `restart`, `status`, `logs` and `doctor` via
`scripts/debug-loom`.

## Verify the requested scope

Run `bash -n` on each changed Bash script. For an orchestrator, check `status`
and `doctor`, exercise the smallest relevant service combination in a bounded
run and stop only processes owned by that run. Never terminate an unrelated
listener or print secrets. State which modes were actually tested and any
unverified startup or health behavior.

For selection checks, see [trigger examples](references/trigger-examples.md).
