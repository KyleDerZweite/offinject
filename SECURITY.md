# Security Policy

## Project maturity

`offinject` is in beta (`0.1.x`). It consolidates two beta libraries. The code is usable, but API refinements and compatibility hardening continue.

## Supported versions

Only the latest `main` branch state is supported for security fixes. The unified package is not published to PyPI yet; until it is, consumers install from the repository or from the archived predecessor packages (`xlinject`, `ppinject`), which no longer receive fixes. There are no maintained backport branches.

## Reporting a vulnerability

Report security issues privately through [GitHub Security Advisories](https://github.com/KyleDerZweite/offinject/security/advisories/new) (preferred) or by email to security@kylehub.dev.

Keep sensitive details out of public issues and pull requests. Include:

- Affected version or commit.
- Reproduction steps and a sanitized sample file.
- Impact assessment.
- Suggested fix, if available.

## Response targets

- Initial acknowledgement: within 7 days.
- Triage decision: within 14 days.
- Fix timeline: depends on severity and maintainer availability.

## Coordinated disclosure

Please allow reasonable time to triage and patch before public disclosure. Remediation notes are published in release notes when fixes ship.

## Scope and threat model

- `offinject` edits OOXML ZIP/XML parts directly. It does not execute macros, formulas or embedded code.
- Parsing untrusted Office files still carries parser and archive-handling risk. Process untrusted files in a sandboxed, least-privilege environment and keep `lxml` and Python updated.
- The library writes to caller-provided output paths and can overwrite files the process can write. Run it with the minimum filesystem permissions needed for the input and output locations.
- Do not process customer workbooks or presentations in shared development environments; use synthetic fixtures.
- Always validate generated files in your own operational context before production use.
