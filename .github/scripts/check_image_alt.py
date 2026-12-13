#!/usr/bin/env python3
"""Verify that every Markdown image has alt text that follows the docs rules
and no title.

For each image, ![alt](url "title"){attributes}:

- The alt text is present. A screen reader reads it in place of the image.
- It starts with a capital letter or a digit and ends with a period.
- It doesn't open with "Image of", "Screenshot of", "Picture of", "Photo of",
  or "Diagram of", with or without "A" or "An" in front. A screen reader
  already announces an image as one.
- The image has no title, neither a quoted title after the URL nor a
  {title=...} attribute. A title only shows as a hover tooltip, which keyboard,
  touch, and most screen reader users never get, so the alt text has to carry
  the description.

An image inside a fenced code block or an inline code span is an example,
not an image, and is skipped. The pages checked are the ones
check_image_paths.py checks: every published Markdown file, so README.md is
exempt.

Pass file paths to check those files instead.

Exits non-zero and prints every offending image, so it can gate CI.
"""
import os
import re
import sys

from check_image_paths import ROOT, doc_files

# ![alt](url) with an optional title ("t", 't', or (t)) and {attributes}.
IMAGE_RE = re.compile(
    r"!\[(?P<alt>[^\]]*)\]"
    r"\(\s*(?:<[^>\n]*>|[^)\s]+)"
    r"(?P<title>\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*\)"
    r"(?P<attrs>\{[^}\n]*\})?"
)
TITLE_ATTR_RE = re.compile(r"(?:^|[\s{])title\s*=")
NAMES_THE_MEDIUM_RE = re.compile(
    r"^(?:an?\s+)?(?:image|screenshot|screen shot|picture|photo|photograph|diagram)\s+of\b",
    re.IGNORECASE,
)
FENCE_RE = re.compile(r"^\s*(```|~~~)")
# An inline code span: a run of backticks, then anything up to the same run.
CODE_SPAN_RE = re.compile(r"(`+).*?\1")


def problems(alt, title, attrs):
    """The rules this image breaks, as short descriptions."""
    found = []
    text = alt.strip()

    if not text:
        found.append("no alt text")
    else:
        if not (text[0].isupper() or text[0].isdigit()):
            found.append("alt text must start with a capital letter or a digit")
        if not text.endswith("."):
            found.append("alt text must end with a period")
        if NAMES_THE_MEDIUM_RE.match(text):
            found.append('alt text must not open with "Image of", "Screenshot of", and the like')

    if title or (attrs and TITLE_ATTR_RE.search(attrs)):
        found.append("remove the title, put the description in the alt text")

    return found


def check_file(path, rel):
    violations = []
    fenced = None

    with open(path, encoding="utf-8") as handle:
        for lineno, line in enumerate(handle, 1):
            fence = FENCE_RE.match(line)
            if fence:
                if fenced is None:
                    fenced = fence.group(1)
                elif fence.group(1) == fenced:
                    fenced = None
                continue
            if fenced is not None:
                continue

            for match in IMAGE_RE.finditer(CODE_SPAN_RE.sub("", line)):
                alt = match.group("alt")
                for problem in problems(alt, match.group("title"), match.group("attrs")):
                    violations.append((rel, lineno, alt.strip(), problem))

    return violations


def main(argv):
    if argv:
        targets = [(os.path.abspath(p), p) for p in argv]
    else:
        targets = [(os.path.join(ROOT, rel), rel) for rel in sorted(doc_files(ROOT))]

    violations = []
    for path, rel in targets:
        violations.extend(check_file(path, rel))

    if violations:
        print(f"Found {len(violations)} problem(s) with image alt text or titles.")
        for rel, lineno, alt, problem in violations:
            print(f"  {rel}:{lineno}  [{alt}]  ->  {problem}")
            # GitHub Actions inline annotation
            print(f"::error file={rel},line={lineno}::{problem}: [{alt}]")
        return 1

    print(
        "OK: every Markdown image has valid alt text and no title "
        f"({len(targets)} files checked)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
