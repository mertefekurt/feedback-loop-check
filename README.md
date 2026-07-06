# Feedback Loop Check

![Feedback Loop Check cover](assets/readme-cover.svg)

> Audit AI feedback loops for consent, sampling, and human review gaps

![stack](https://img.shields.io/badge/stack-Python-16a34a?style=flat-square) ![python](https://img.shields.io/badge/python-3.11-dc2626?style=flat-square) ![license](https://img.shields.io/badge/license-MIT-7c3aed?style=flat-square) ![ci](https://img.shields.io/badge/ci-GitHub%20Actions-0891b2?style=flat-square)

## At a glance

| Area | Detail |
| --- | --- |
| Focus | feedback loops |
| Command | `feedback-loop-check` |
| Formats | text, JSON, JSONL, CSV |
| Output | Markdown table or JSON |

## What it checks

| Rule | Severity | What it catches |
| --- | --- | --- |
| `missing-consent` | high | feedback consent unclear |
| `sample-all` | medium | all feedback is sampled |
| `missing-review` | low | human review cadence missing |

## Try it locally

```bash
python -m pip install -e ".[dev]"
feedback-loop-check examples/sample.txt
feedback-loop-check examples/sample.txt --json --fail-on medium
```

## Notes from the code

`rules.py` keeps the project policy explicit, while `core.py` handles parsing and report rendering. The CLI stays thin on purpose so the checks are easy to test.

## Verify

```bash
python -m pip install -e ".[dev]"
ruff check .
pytest
python -m feedback_loop_check --help
```
