"""make.fun one-liner entry: One Line on Next Week: Bitcoin and AI Agents.

Writes a single original sentence, the boldest and funniest prediction
for what Bitcoin and AI agents will do next week, to
$MAKEFUN_OUTPUT_DIR/entry.txt as bytes, with no trailing newline.
"""

import os

LINE = "Next week Bitcoin crashes 15% after every AI agent on the internet sells at the exact same millisecond, then they all blame each other in the group chat."

assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
assert LINE.strip(), "line must not be blank"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
