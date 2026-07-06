# Feedback Loop Check

| Detail | Value |
| --- | --- |
| Area | operations |
| Entry | `feedback-loop-check` |
| Input | plain text |
| Output | terminal findings, optional JSON |

![Feedback Loop Check cover](assets/readme-cover.svg)

## Review intent

Audit AI feedback loops for consent, sampling, and human review gaps. The command is intentionally direct so it can sit in a local review, a CI step, or a one-off audit.

## Review path

![Workflow diagram](assets/readme-diagram.svg)

## Review notes

- `missing-consent` - feedback consent unclear (high); document consent basis.
- `sample-all` - all feedback is sampled (medium); justify full capture or sample down.
- `missing-review` - human review cadence missing (low); define review cadence.

## Fresh clone path

```bash
git clone https://github.com/mertefekurt/feedback-loop-check.git
cd feedback-loop-check
python -m pip install -e ".[dev]"
feedback-loop-check examples/sample.txt
```
