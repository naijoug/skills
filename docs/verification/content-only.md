# Content-only verification

Use for Markdown or catalog edits that do not change renderer, navigation logic,
dependencies or tooling. Project instructions and requested checks take precedence.

Read status and the owned diff. Include new/untracked owned files explicitly.
Discover existing checks from package scripts, CI and documentation rather than
inventing a required checker. Verify frontmatter, changed local links, includes
and catalog targets. Confirm new targets will be included in the change.

Run `git diff --check -- <owned paths>` for whitespace only. If the project has a
scoped content checker, inspect its actual checked file list. Rendering syntax,
navigation or checker changes need the relevant build/test. Honor an explicitly
requested full preview or build. State gaps rather than treating whitespace as
proof that links or rendering work.

Preserve unrelated work. Stage or commit only when authorized, using explicit
paths and inspected hunks. Report actual checks, their limits and remaining work.
