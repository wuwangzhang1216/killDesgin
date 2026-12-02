#!/usr/bin/env python3
"""Validate a visual review and aggregate the reviewer's ratings."""

import argparse
import json
from pathlib import Path
import sys


WEIGHTS = {
    "hierarchy": 20,
    "layout": 15,
    "typography": 10,
    "visual_identity": 15,
    "responsive": 15,
    "interaction": 15,
    "accessibility": 10,
}
THRESHOLD = 85
MINIMUM_RATING = 3


def require_fields(value, label, required, optional=()):
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be an object")
    missing = set(required) - value.keys()
    if missing:
        raise ValueError(f"{label} is missing {', '.join(sorted(missing))}")
    unknown = value.keys() - set(required) - set(optional)
    if unknown:
        raise ValueError(f"{label} has unknown fields {', '.join(sorted(unknown))}")


def require_text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be a non-empty string")


def require_list(value, label):
    if not isinstance(value, list):
        raise ValueError(f"{label} must be an array")


def require_text_list(value, label):
    require_list(value, label)
    for index, item in enumerate(value):
        require_text(item, f"{label}[{index}]")


def screenshot_ids(screenshots):
    require_list(screenshots, "screenshots")
    fields = ("id", "location", "route", "viewport", "state")
    ids = set()
    for index, screenshot in enumerate(screenshots):
        label = f"screenshots[{index}]"
        require_fields(screenshot, label, fields)
        for field in fields:
            require_text(screenshot[field], f"{label}.{field}")
        screenshot_id = screenshot["id"]
        if screenshot_id in ids:
            raise ValueError(f"duplicate screenshot id {screenshot_id!r}")
        ids.add(screenshot_id)
    return ids


def validate_ratings(ratings, ids):
    require_fields(ratings, "ratings", WEIGHTS)
    for dimension, rating in ratings.items():
        label = f"ratings.{dimension}"
        require_fields(rating, label, ("score", "evidence", "captures"))
        score = rating["score"]
        if type(score) is not int or not 0 <= score <= 4:
            raise ValueError(f"{label}.score must be an integer from 0 to 4")
        require_text(rating["evidence"], f"{label}.evidence")
        captures = rating["captures"]
        require_text_list(captures, f"{label}.captures")
        if not captures:
            raise ValueError(f"{label}.captures must cite at least one screenshot id")
        unknown = set(captures) - ids
        if unknown:
            raise ValueError(f"{label}.captures has unknown ids {', '.join(sorted(unknown))}")
        if len(set(captures)) != len(captures):
            raise ValueError(f"{label}.captures repeats a screenshot id")


def evaluate(review):
    require_fields(
        review,
        "review",
        ("status", "screenshots", "blockers", "measurements"),
        ("ratings", "reason"),
    )
    status = review["status"]
    if status not in ("rated", "unrated"):
        raise ValueError("review.status must be 'rated' or 'unrated'")
    ids = screenshot_ids(review["screenshots"])
    blockers = review["blockers"]
    require_text_list(blockers, "blockers")
    require_text_list(review["measurements"], "measurements")

    if status == "unrated":
        reason = review.get("reason")
        require_text(reason, "review.reason")
        if review.get("ratings", {}) != {}:
            raise ValueError("unrated review must omit ratings or provide an empty object")
        return {"status": "unrated", "score": None, "reason": reason, "blockers": blockers}, 3

    if "reason" in review:
        raise ValueError("rated review must omit reason")
    if not ids:
        raise ValueError("rated review must include screenshots")
    ratings = review.get("ratings")
    validate_ratings(ratings, ids)
    score = sum(ratings[dimension]["score"] * weight for dimension, weight in WEIGHTS.items()) / 4
    below_minimum = {
        dimension: ratings[dimension]["score"]
        for dimension in WEIGHTS
        if ratings[dimension]["score"] < MINIMUM_RATING
    }
    passed = score >= THRESHOLD and not below_minimum and not blockers
    return {
        "status": "pass" if passed else "revise",
        "score": score,
        "threshold": THRESHOLD,
        "minimum_rating": MINIMUM_RATING,
        "below_minimum": below_minimum,
        "blockers": blockers,
    }, 0 if passed else 1


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(
        description="Compute a weighted score from screenshot-backed ratings using the visual review schema.",
        epilog="Exit codes: 0 passed, 1 needs revision, 2 invalid input, 3 unrated with reason.",
    )
    parser.add_argument("review", metavar="REVIEW.json", help="UTF-8 review JSON file or '-' for stdin")
    args = parser.parse_args()
    try:
        source = sys.stdin.read() if args.review == "-" else Path(args.review).read_text(encoding="utf-8")
        review = json.loads(source, object_pairs_hook=unique_object)
        result, code = evaluate(review)
    except (OSError, ValueError) as error:
        print(f"Invalid review input ({error})", file=sys.stderr)
        return 2

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return code


if __name__ == "__main__":
    sys.exit(main())
