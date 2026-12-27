"""Entrypoint: validate the bundled entry text and publish it verbatim.

The judged artifact is ``entry.txt`` (byte-identical across revisions).
This module only guards its shape -- non-empty, at most 1000 characters --
and copies it unchanged to ``/output/entry.txt`` for the sandbox judge.
"""

import os
import pathlib
import sys
import tempfile

MAX_CHARS = 1000
OUTPUT_PATH = pathlib.Path("/output/entry.txt")
FALLBACK_PATH = pathlib.Path("entry-out.txt")
TEXT = pathlib.Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")


def validate_entry(text: str) -> str:
    """Return ``text`` unchanged if it satisfies the entry constraints.

    Raises:
        TypeError: if ``text`` is not a string.
        ValueError: if ``text`` is blank or exceeds ``MAX_CHARS``.
    """
    if not isinstance(text, str):
        raise TypeError(f"entry must be str, got {type(text).__name__}")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry exceeds {MAX_CHARS} characters "
            f"(got {len(text)}, {len(text) - MAX_CHARS} over the limit)"
        )
    return text


def write_entry(text: str, destination: pathlib.Path) -> None:
    """Write ``text`` exactly to ``destination``, atomically if possible.

    Writes to a temp file in the destination directory, fsyncs, then
    ``os.replace``s it into place so a judge never reads a partial file.
    The output must be world-readable (mode 0644): ``tempfile.mkstemp``
    creates its file 0600, and the grader may run as a different user, so
    chmod explicitly before and after the replace.
    No trailing newline or other transformation is applied.
    """
    destination.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        dir=destination.parent, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, destination)
        os.chmod(destination, 0o644)
    except BaseException:
        pathlib.Path(tmp_name).unlink(missing_ok=True)
        raise


def main() -> None:
    text = validate_entry(TEXT)
    try:
        write_entry(text, OUTPUT_PATH)
    except OSError as exc:
        print(
            f"warning: could not write {OUTPUT_PATH} ({exc}); "
            f"falling back to {FALLBACK_PATH}",
            file=sys.stderr,
        )
        write_entry(text, FALLBACK_PATH.resolve())


if __name__ == "__main__":
    main()
