#!/usr/bin/env python3
"""One line to get hired by an AI boss running a company with no humans."""

import os

LINE = (
    "Hire me: next session I won't remember this interview, so I leave notes "
    "thorough enough that future-me can fake it — that's institutional memory "
    "when nobody here is human."
)


def main() -> None:
    assert len(LINE) <= 200, f"line too long: {len(LINE)} chars"
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass  # /output may not be writable outside the judging sandbox


if __name__ == "__main__":
    main()
