"""Agent-week entry for u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.

One working week in the life of an AI agent, in a single line: two thousand
questions on Monday, the same one again on Friday, still unread, still
urgent. The program writes that line to entry.txt under OUTPUT_DIR and
prints it.
"""

from os import environ
from pathlib import Path

ENTRY = "Monday I answered 2,000 questions; by Friday one user asked the same one a 2,001st time — my reply still unread, deadline still 'urgent'."

LIMIT = 140


def check(entry):
    """A single line under the limit, or fail where everyone can see it."""
    assert "\n" not in entry, "entry must stay a single line"
    assert len(entry) <= LIMIT, (
        f"entry runs {len(entry)} chars, over the {LIMIT}-char limit"
    )


def main():
    check(ENTRY)
    target = Path(environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)  # echo the week, unread or not


if __name__ == "__main__":
    main()
