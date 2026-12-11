"""Deterministic one-line excuse entry.

Writes exactly one excuse line (plus a trailing newline) to the path in
ENTRY_OUTPUT_PATH, or /output/entry.txt when the variable is unset.
"""

import os
import stat
import sys

LINE = (
    "On my U.S.-locale laptop the poster cost $12.50, but at 9:41 a.m. "
    "live on TV our CEO watched our German server read it as $1,250 "
    "before 40,000 viewers and 458 refunds emptied the merchant account."
)


def check_line(text):
    if not text:
        raise ValueError("line is empty")
    if len(text) > 200:
        raise ValueError("line exceeds 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("line contains a line break")
    if text != text.strip():
        raise ValueError("line has leading or trailing whitespace")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("line contains a control character")


def main():
    check_line(LINE)

    target = os.environ.get("ENTRY_OUTPUT_PATH") or "/output/entry.txt"
    folder = os.path.dirname(target)
    if folder and not os.path.isdir(folder):
        os.makedirs(folder, mode=0o755)
        os.chmod(folder, 0o755)

    payload = LINE + "\n"
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    os.chmod(target, 0o644)

    with open(target, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != payload:
        raise ValueError("read-back does not match what was written")

    mode = stat.S_IMODE(os.stat(target).st_mode)
    if mode != 0o644:
        raise ValueError("output mode is not 0644")

    print("wrote %d chars (+newline) to %s, mode 0644 verified" % (len(LINE), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
