"""Alarm clock excuse entry: writes one funny line to entry.txt."""

import os

LINE = (
    "The snooze button begged me not to: you have pressed it 11 times "
    "a morning since March and it now flinches before your hand arrives."
)


def check(line):
    # Gate: one line, English text, 1..200 characters, not only whitespace.
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line and "\r" not in line
    assert line.strip() == line and line.strip()
    return line


def main():
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(line.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
