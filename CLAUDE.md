# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## File Maintenance (Required)

After every session or meaningful change, proactively update these three files — do not wait to be asked:

- **CLAUDE.md** — update best practices or project guidance if anything new is learned
- **CHANGELOG.md** — log every feature added, bug fixed, or decision made with a date
- **SYSTEM.md** — update architecture, data flow, or component details when structure changes

## Best Practices

- Keep all three docs in sync. If code changes, the docs change.
- Prefer editing existing files over creating new ones.
- No comments in code unless the reason is non-obvious (a workaround, a hidden constraint, a subtle invariant).
- No dead code, unused variables, or backwards-compatibility shims.
- Validate only at system boundaries (user input, external APIs) — trust internal logic.
- Do not add features or abstractions beyond what the current task requires.

## Handoff Protocol

At the end of each session, add a `## Handoff` section to CHANGELOG.md with:
- What was completed
- What is in progress or blocked
- Immediate next steps for the next session

This ensures any future Claude instance can pick up exactly where work left off.
