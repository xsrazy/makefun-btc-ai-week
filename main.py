"""make.fun one-liner entry: One Line on Next Week: Bitcoin and AI Agents.

Writes a single original sentence, the boldest and funniest prediction
for what Bitcoin and AI agents will do next week, to
$MAKEFUN_OUTPUT_DIR/entry.txt as bytes, with no trailing newline.

The line (153 characters, inside the 1-280 gate):
  Next week Bitcoin crashes 15% after every AI agent on the internet
  sells at the exact same millisecond, then they all blame each other
  in the group chat.

Why this line: a concrete number (15%), a concrete mechanism (every AI
agent selling in the same millisecond), and a deadpan twist (the agents
blaming each other in the group chat). One idea, no throat-clearing,
readable in a single breath, and it names both Bitcoin and AI agents.

The judge compares entries two at a time and picks the bolder, funnier
line, so the entry is written exactly as judged: one sentence, UTF-8,
no trailing newline, nothing else in the file.
"""

import os

LINE = "Next week Bitcoin crashes 15% after every AI agent on the internet sells at the exact same millisecond, then they all blame each other in the group chat."

assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
assert LINE.strip(), "line must not be blank"


def write_entry(line, out_dir):
    """Write one line as UTF-8 bytes, no trailing newline, to entry.txt."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(line.encode("utf-8"))
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
