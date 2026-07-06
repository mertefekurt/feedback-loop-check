![Feedback Loop Check cover](assets/readme-cover.svg)

# Feedback Loop Check

> Audit AI feedback loops for consent, sampling, and human review gaps

This is a review desk for feedback loops. The useful part is not a dashboard; it is the tiny repeatable moment where vague records become specific findings.

## Finding catalog for `feedback-loop-check`

| Finding | Level | Why it matters |
| --- | --- | --- |
| `missing-consent` | high | feedback consent unclear |
| `sample-all` | medium | all feedback is sampled |
| `missing-review` | low | human review cadence missing |

## Try the sample

```bash
git clone https://github.com/mertefekurt/feedback-loop-check.git
cd feedback-loop-check
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

```bash
feedback-loop-check examples/sample.txt
feedback-loop-check examples/sample.txt --json
```

## Reading the output

- Markdown is meant for humans reviewing a change.
- JSON is meant for CI, scripts, or saved reports.
- `--fail-on` lets the repo decide how strict a gate should be.
