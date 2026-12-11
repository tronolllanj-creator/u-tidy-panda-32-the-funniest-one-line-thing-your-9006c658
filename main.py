"""Writes the submission line to the configured output directory."""

import os
import sys

LINE = "I had sixty-four tabs open, and I am leaving them all unread on purpose."


def main() -> int:
    out_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out_dir = "/output" if not out_env else out_env

    line_bytes = (LINE + "\n").encode("utf-8")
    content = line_bytes

    if not (1 <= len(content) <= 120):
        raise ValueError("content length out of range")
    if not content.strip():
        raise ValueError("content is only whitespace")
    if content.count(b"\n") != 1:
        raise ValueError("content must contain exactly one newline")

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(content)

    if os.path.abspath(out_dir) != os.path.abspath("/output"):
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "wb") as f:
                f.write(content)
        except OSError:
            pass

    print(f"{out_path} written; 120-char gate passed")
    print(len(content))
    return 0


if __name__ == "__main__":
    sys.exit(main())
