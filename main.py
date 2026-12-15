#!/usr/bin/env python3
"""Tiny Holiday entry for make.fun.

A holiday for drafts, diets and drawers
that are 90% done and emotionally complete.
"""

from pathlib import Path

HOLIDAY_LINE = "National Almost-Finished-It Day: for every draft, diet, and drawer that is 90% done and emotionally complete."

HARNESS_FOLDER = "/output"
LOCAL_FOLDER = "output"
RESULT_NAME = "entry.txt"


def pick_output():
    import os

    setting = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(setting) if setting else Path(HARNESS_FOLDER)


def write_result(folder):
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / RESULT_NAME
    destination.write_text(HOLIDAY_LINE, encoding="utf-8")
    return destination


def main_entry():
    # One line, inside the 140-character limit.
    try:
        write_result(pick_output())
    except OSError:
        write_result(Path(LOCAL_FOLDER))
    print(HOLIDAY_LINE)


if __name__ == "__main__":
    main_entry()
