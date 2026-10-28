---
name: ng-design-inline-command-palette-minimum
description: Add a small inline command surface to an existing search field, with real action routing, keyboard access and observable feedback.
---

# Inline commands in search

Use when the requested design keeps search as the primary task and adds a few
commands nearby. A global command overlay or complex argument flow needs its own
design; do not substitute this pattern for an explicit user request.

## Design the smallest real command set

Map each proposed command to an existing action and its availability. Exclude
invented actions. Keep destructive or multi-target actions in their established
confirmation flow until an equivalent flow is designed.

Preserve normal search. Use an explicit command trigger, such as `>`, and show a
small initial set; allow filtering to reveal less frequent commands. Match stable
IDs and keywords rather than changing titles or transient warning text.

Keep command data and filtering separate from UI state and side effects. The
execution layer must enforce availability; aria-disabled alone does not prevent
an action. Unavailable rows may remain focusable to explain their reason, but
must not execute the underlying command.

## Keyboard and feedback contract

- Arrow keys move the active row; Enter attempts the selected command.
- Escape leaves command mode; typing clears obsolete command feedback.
- Expose the active row, selection, expansion and unavailable state through the
  appropriate accessible combobox/listbox pattern used by the product.
- Announce unavailable reasons locally. Preserve pending, success, failure and
  fallback feedback after successful commands clear the query and remove rows.

Verify normal search, filtering, availability enforcement and actual keyboard
execution. Include an unavailable action that must not run. Use existing project
UI tests or a small DOM proof; attribute presence alone is not interaction proof.
Run relevant project checks and report unverified accessibility behavior.

For a requested decision record or concrete output example, read
[implementation example](references/implementation-example.md). Adapt it to the
actual product; the example does not require a new layer or fixed row count.

Deliver the implemented command set, verified behavior and material gaps.
For routing maintenance, see [trigger examples](references/trigger-examples.md).
