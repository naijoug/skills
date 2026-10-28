# Archived skill sources — 2026-10-28

Six former active packages are preserved here. Entry filenames end in `.disabled`
to prevent recursive import. `manifest.json` records original paths, replacements,
reference destinations and per-file SHA-256 hashes. Content is the pre-change
working copy; archived source is historical evidence, not an active dependency.

The who-am-i package contains known HTML embedding, redaction, nested-message
parsing and incremental-history defects. It also uses unvalidated ability-scoring
heuristics. Do not reactivate it without redesign and isolated verification.
Its previous tests are retained in `retired-tests/` with their own hash record.

Restore one package only after checking its old path is unused. Copy it there,
restore `SKILL.md` and `skill.yaml` filenames, then resolve defects and install
explicitly. Prefer the replacement workflows for merged entries.

See [migration and usability report](../../../docs/skills-consolidation-2026-10-28.md).
