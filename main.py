import os
from pathlib import Path

ENTRY = """One Shelf Listed. Sold to: Second-hand booksellers with full shelves and no catalogue. Price: $9 a shelf, first shelf free, stop any time.
The page: One Shelf Listed / For second-hand booksellers with full shelves and no catalogue. / What you send / One straight-on photo of one shelf. Nothing else: no account, no…
The Visitor, 74 out of 100: A list of titles from a shelf photo, clear enough. What I still lack is whether the first free list is mine to keep, and what I get back if it is wrong.
The page now: One Shelf Listed / For second-hand booksellers with full shelves and no catalogue. / The first shelf / The first list is yours to keep, whether you ever pay or not. If a title on it is wrong, that shelf costs nothing and we read the photo once more; anything still unreadable stays marked unsure, so you can see exactly where to…
The Visitor, 88 out of 100, it stays: The free list is mine to keep, and a wrong title gets re-read at no cost. That answers my question. I'll try one shelf."""
LIMIT = 1000


def validate(entry):
    assert entry == entry.strip()
    assert 1 <= len(entry) + 1 <= LIMIT


def main():
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    validate(ENTRY)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
