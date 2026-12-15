"""Fail the release if the git tag and setup.py disagree.

v2.1 and v2.1.0 both match version 2.1.0.
"""

import os
import pathlib
import re
import sys


def norm(value):
    parts = value.split(".")
    while len(parts) < 3:
        parts.append("0")
    return tuple(int(part) for part in parts[:3])


def main():
    tag = os.environ.get("GITHUB_REF_NAME", "")
    if not tag.startswith("v"):
        sys.exit("Tag must look like v2.2.0")
    text = pathlib.Path("setup.py").read_text(encoding="utf-8")
    match = re.search(r'version\s*=\s*["\']([^"\']+)["\']', text)
    if not match:
        sys.exit("setup.py has no version")
    if norm(tag[1:]) != norm(match.group(1)):
        sys.exit(f"Tag {tag} does not match setup.py version {match.group(1)}")
    print(f"Releasing {match.group(1)}")


if __name__ == "__main__":
    main()
