#!/usr/bin/python3
"""Check that each prompt template in prompts/ is complete and usable.

Run from the prompt_patterns_library folder:
    python3 -I tests/check_prompts.py

Checks, per template file:
1. The four required fields exist and are not empty: Role, Task,
   Input Placeholder and Expected Output.
2. Input Placeholder names at least one placeholder such as [CODE_BLOCK].
3. Expected Output names a concrete output format (table, list, etc.).
4. Filling every placeholder with sample values leaves no bracket
   placeholder unresolved. This is the rendered prompt the AI would receive.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPTS = ROOT / "prompts"
REQUIRED = ["Role", "Task", "Input Placeholder", "Expected Output"]
FORMAT_WORDS = ["table", "list", "bullet", "numbered", "markdown",
                "snippet", "code", "json", "findings", "entry", "file",
                "rows", "row", "sentences", "sentence", "block"]
PLACEHOLDER = re.compile(r"\[[A-Z][A-Z_]*\]")
FIELD = re.compile(r"^\*\*(?P<name>[^*]+)\*\*:\s*(?P<value>.+?)\s*$", re.M)

# Sample values used to render each prompt the way the user would fill it.
SAMPLE = "def add(a, b):\n    return a + b"


def read_fields(text):
    fields = {}
    for match in FIELD.finditer(text):
        fields[match.group("name").strip()] = match.group("value").strip()
    return fields


def render(value):
    """Replace every [PLACEHOLDER] with a sample value."""
    return PLACEHOLDER.sub(lambda m: SAMPLE if "CODE" in m.group(0) else "sample", value)


def check(path):
    problems = []
    text = path.read_text(encoding="utf-8")
    fields = read_fields(text)

    for name in REQUIRED:
        if name not in fields or not fields[name]:
            problems.append(f"missing or empty field: {name}")

    placeholders = PLACEHOLDER.findall(fields.get("Input Placeholder", ""))
    if not placeholders:
        problems.append("Input Placeholder has no [PLACEHOLDER] name")

    expected = fields.get("Expected Output", "").lower()
    if not any(word in expected for word in FORMAT_WORDS):
        problems.append("Expected Output does not name a format")

    rendered = " ".join(render(v) for v in fields.values())
    leftover = PLACEHOLDER.findall(rendered)
    if leftover:
        problems.append(f"unresolved placeholders after fill: {leftover}")

    return problems


def main():
    files = sorted(p for p in PROMPTS.glob("*.md") if p.name != "prompt-use-cases-index.md")
    if len(files) < 10:
        print(f"FAIL: expected at least 10 templates, found {len(files)}")
        return 1

    failed = 0
    for path in files:
        problems = check(path)
        if problems:
            failed += 1
            print(f"FAIL {path.name}")
            for p in problems:
                print(f"     - {p}")
        else:
            print(f"PASS {path.name}")

    print(f"\n{len(files) - failed} of {len(files)} templates passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
