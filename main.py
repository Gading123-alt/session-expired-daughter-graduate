"""Session Expired: the 612-word cover letter vs. the cookie preferences.

One mechanism, one wince: the system deletes 43 minutes of real work due
at midnight, yet preserves the trivial cookie consent forever. The joke
lands on the final word.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = (
    "Please log in again: your session expired at 11:57 p.m. after 43 "
    "minutes of typing, deleting your 612-word cover letter due at "
    "midnight—but we kept your cookie preferences safe forever."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
