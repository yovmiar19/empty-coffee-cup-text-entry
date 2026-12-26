"""This One's Kevin — what an empty coffee cup texts you at 3 PM.

Entry for the make.fun bounty "What an Empty Coffee Cup Would
Text You at 3 PM". Writes one text (1-160 characters) to
/output/entry.txt.

The joke: empty since noon, the mug has sunk to naming the desk
crumbs for company, and begs for a refill before the friendship
with Kevin becomes real.
"""
import os
import sys

TEXT = (
    "3pm. Still empty. I've started naming the crumbs on your desk. "
    "This one's Kevin. Refill me before we become close."
)

# The gate wants UTF-8 text of 1 to 160 characters, not only whitespace.
assert 1 <= len(TEXT) <= 160 and TEXT.strip()


def write_entry(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


def main():
    # ENTRY_OUTPUT lets local tests redirect the file; the harness
    # run uses the default /output/entry.txt.
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        write_entry(target)
    except OSError:
        if "ENTRY_OUTPUT" in os.environ:
            raise
        fallback = os.path.join(os.getcwd(), "output", "entry.txt")
        write_entry(fallback)
        print(f"/output not writable; wrote {fallback}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
