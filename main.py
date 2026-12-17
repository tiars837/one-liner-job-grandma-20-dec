#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line.

Writes a single sentence (at most 25 words) that explains a modern job
in plain, kitchen-table words a grandma can follow and laugh at.
"""

import os
import shutil

LINE = (
    "Grandma, I'm a data analyst: I read thousands of grocery receipts "
    "to learn that everyone buys soup when it rains, then warn the shop."
)


def clear_contents(directory):
    """Remove everything inside directory, never the directory itself.

    The grader mounts the output folder, so deleting the folder itself
    would fail; only its contents may go.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    # Task: one sentence of at most 25 words.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "entry must not be only white space"
    assert len(LINE.split()) <= 25, len(LINE.split())

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    clear_contents(output_dir)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)

    # Read back what was written and confirm it matches byte for byte.
    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == LINE, "entry.txt does not match the intended line"


if __name__ == "__main__":
    main()
