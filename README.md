# feedback-loop-check

> Audit AI feedback loops for consent, sampling, and human review gaps.

## Quick start Overview

Audit AI feedback loops for consent, sampling, and human review gaps. It solves review drift by turning plain-text plans into deterministic CI-friendly findings.

## Input Contract 21

Accepts feedback loop plan. The reader supports plain text, JSON, JSONL, and CSV so the
tool can fit into scripts, CI jobs, and review exports.

## CLI Walkthrough 21

```bash
python -m pip install -e ".[dev]"
feedback-loop-check examples/sample.txt
feedback-loop-check examples/sample.txt --json --fail-on medium
python -m feedback_loop_check --help
```

## Rule Surface 21

| Rule | Severity | Meaning |
|---|---:|---|
| `missing-consent` | high | feedback consent unclear |
| `sample-all` | medium | all feedback is sampled |
| `missing-review` | low | human review cadence missing |

## Validation Notes 21

```bash
ruff check .
pytest
python -m feedback_loop_check --help
```

Example risky input:

```text
collect thumbs_down consent missing sample all human_review none
```

Architecture: `cli.py` handles arguments, `core.py` reads and evaluates records, and
`rules.py` keeps the project-specific policy explicit.

License: MIT.
