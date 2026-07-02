from __future__ import annotations

from feedback_loop_check.models import Rule

PROJECT_NAME = 'feedback-loop-check'
SUMMARY = 'Audit AI feedback loops for consent, sampling, and human review gaps.'
SAMPLE_RISK = 'collect thumbs_down consent missing sample all human_review none'
SAMPLE_CLEAN = 'collect thumbs_down consent recorded sample 10% human_review weekly'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "service", "endpoint", "field", "event")

RULES = (
    Rule(
        code='missing-consent',
        severity='high',
        pattern='consent\\s+(missing|none|unknown)',
        message='feedback consent unclear',
        recommendation='document consent basis',
    ),
    Rule(
        code='sample-all',
        severity='medium',
        pattern='sample\\s+all',
        message='all feedback is sampled',
        recommendation='justify full capture or sample down',
    ),
    Rule(
        code='missing-review',
        severity='low',
        pattern='human_review\\s+(none|missing|unknown)',
        message='human review cadence missing',
        recommendation='define review cadence',
    ),
)
