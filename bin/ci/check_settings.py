"""Maintainer check, using an administrator's read access outside PR jobs.

gh api repos/graphistry/gfql --jq .security_and_analysis | python bin/ci/check_settings.py
"""
import json
import sys

REQUIRED = (
    "secret_scanning",
    "secret_scanning_ai_detection",
    "secret_scanning_non_provider_patterns",
    "secret_scanning_push_protection",
    "secret_scanning_validity_checks",
)


def missing(settings):
    if not isinstance(settings, dict):
        return list(REQUIRED)
    return [
        key for key in REQUIRED
        if not isinstance(settings.get(key), dict) or settings[key].get("status") != "enabled"
    ]


if __name__ == "__main__":
    errors = missing(json.load(sys.stdin))
    if errors:
        sys.exit("Missing or disabled: " + ", ".join(errors))
