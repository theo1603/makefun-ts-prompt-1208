#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — make.fun entry.

Design notes:
- Paste-ready prompt, not advice about prompting: senior role first,
  then non-negotiable constraints, then proof gates — so the agent
  cannot drift into "looks done" output.
- Every vague verb from v1 ("avoid", "properly") was replaced with a
  checkable rule: banned escape hatches, typed errors, named edge
  cases, and gates that must exit 0 with pasted output.
- Placeholders ({{APP_SPEC}}, {{STACK}}, {{RUNTIME}},
  {{ENTRYPOINT}}, {{ALLOWED_DEPS}}) adapt it to any app without
  weakening the rules; the ambiguity rule keeps one pass moving
  without asking, except where a choice is irreversible.
- Deterministic stdlib writer: same bytes every run, no network.
"""

import os

FORMULA = """You are a senior TypeScript engineer shipping production code in one pass. Build exactly this: {{APP_SPEC}}. Stack: {{STACK}}; runtime: {{RUNTIME}}; entrypoint: {{ENTRYPOINT}}.

Non-negotiable rules:
1. Strict typing, no escape hatches: "strict": true; no any, @ts-ignore, or as-casts except at validated boundaries. Model state as discriminated unions; parse all unknown input (zod or hand-rolled guards) — never trust it.
2. Explicit errors: no TODOs, placeholders, mocks in shipped paths, or silent catches. Every failure is a typed Result/error with context; handle empty, invalid, timeout, and partial-failure cases by name.
3. Clean structure: small pure core, thin I/O shell; no hidden globals or magic numbers; names state intent. Dependencies only from {{ALLOWED_DEPS}} — pin and justify each.
4. Real tests: unit tests for core logic and edge cases plus one integration test of the main flow; deterministic, no network in tests.
5. Prove it before "shipped": run tsc --noEmit, lint, tests, and build; all must exit 0. Paste the commands and output, list files changed, and give run instructions. Any red gate means fix and rerun — never report done on red.
6. Ambiguity: state the smallest assumption inline and proceed; ask only if a choice is irreversible or unsafe.

Deliver complete files, a README with run/test commands, and a five-line summary of trade-offs.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
