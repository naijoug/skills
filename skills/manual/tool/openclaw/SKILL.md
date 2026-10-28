---
name: ng-tool-openclaw
description: Inspect or manage a local OpenClaw gateway and its channels within the requested diagnostic or service-operation scope.
---

# OpenClaw gateway operations

Resolve the installed CLI with `command -v openclaw` and check `openclaw --version`.
Consult the relevant subcommand's `--help` before using flags; do not assume a
saved command catalog matches the installed version. If absent, report the missing
CLI without automatically installing software or initializing an account.

## Diagnose with bounded reads

Start with the requested status or symptom. Common read commands are
`openclaw status`, `openclaw gateway status` and `openclaw doctor`.
Use channel status only when the issue concerns channels.

For recent logs, versions supporting these flags can use:

```bash
openclaw logs --limit 50 --max-bytes 64000 --timeout 10000 --plain
```

Do not add `--follow` for a one-off question. If live following is explicitly
requested, set a bounded observation window and stop the process afterward unless
the user requests a persistent monitor. Redact credentials and private messages
from reported logs. Do not reveal auth tokens or dump the complete config.

## Perform only the requested change

For an already installed service, use the supported `gateway start`, `stop` or
`restart` command. Starting an existing daemon does not require onboarding or
force installation. Use foreground `gateway run` only when that execution mode
fits the request; keep ownership of its process and verify the resulting status.

A diagnosis request does not authorize `doctor --fix`, `gateway install --force`,
credential rotation, channel login, or terminating another process. Apply those
only when the user's request or existing authorization covers the specific repair.
Do not ask again for a repair already authorized. Inspect occupied-port ownership
before acting; never kill an unrelated listener solely to free the default port.

Use supported config commands for requested settings. Verify the affected state,
not a full config dump. Preserve the selected gateway, profile and environment;
do not broaden network exposure or switch account because a default exists.

## Deliver

Report observed status, relevant redacted errors, actions actually performed,
verification and any specific missing input. A diagnostic result can be complete
without changing service state. For routing maintenance, see
[trigger examples](references/trigger-examples.md).
