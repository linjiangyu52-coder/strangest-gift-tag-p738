#!/usr/bin/env python3
"""Entry for make.fun: The Strangest Gift Tag Under the Christmas Tree.

The whole entry is one fictional gift tag of at most 120 characters.
The joke is built like a label first and a confession second: the
To/From line sounds ordinary, then each short sentence quietly makes
the story worse, until the last two words forbid the obvious question.

Running this program writes the tag to /output/entry.txt (the path the
competition harness reads), or to ./entry.txt when /output is absent,
and verifies the tag against the gate before writing anything.
"""

import os
import sys

MAX_CHARS = 120

TAG = (
    "To: the babysitter, from the twins: we were good. "
    "The hamster wasn't. Inside: a new hamster. Same name. No questions."
)


def check(tag):
    """Return a list of gate violations; empty means the tag is valid."""
    problems = []
    if not tag.strip():
        problems.append("tag is empty or only white space")
    if len(tag) > MAX_CHARS:
        problems.append(f"tag is {len(tag)} characters, over {MAX_CHARS}")
    if tag != tag.strip():
        problems.append("tag has leading or trailing white space")
    if "\n" in tag or "\r" in tag:
        problems.append("tag must be a single line")
    try:
        tag.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("tag is not encodable as UTF-8")
    return problems


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    problems = check(TAG)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TAG)
    print(TAG)
    print(f"({len(TAG)} of at most {MAX_CHARS} characters, written to {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
