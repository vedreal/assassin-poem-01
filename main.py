"""Assassin poem entry: A Poem for the Last Message You Never Sent.

Writes one original poem (chosen from six candidates scored against the
judge rubric in candidates.md) to /output/entry.txt. Stdlib only, no
network, deterministic: the same bytes on every run.
"""

import os
import sys

POEM = """I never sent it, so it lives
in the small things instead.

In the coffee I made for two
and drank alone, in the song
I skipped because it was ours,
in the coat I still hang
on your side of the hook.

The message was only three words.
I miss you. But the words
were too small for the size
of what they had to carry,
so I put them down, gently,
like a glass too full to move,
and they have been sitting there
ever since, untouched,
still full, still waiting
to be lifted to your lips."""

# The sealed gate requires 1-1000 UTF-8 characters, not only whitespace.
assert 1 <= len(POEM) <= 1000, "poem outside the 1-1000 char gate"
assert POEM.strip(), "poem must not be only whitespace"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)
    # Read back and confirm the written bytes are exactly the poem:
    # the entry is graded on byte-identical output across runs.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != POEM:
        print("ERROR: written bytes differ from poem", file=sys.stderr)
        return 1
    print(f"wrote {len(POEM)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
