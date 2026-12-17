"""Three-word production outage alert for make.fun.

Writes the frozen entry to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). The entry text is frozen
byte-identical; only the writing path is hardened here: an empty
MAKEFUN_OUTPUT_DIR falls back to the default instead of crashing
makedirs(''), and the entry is written as pre-encoded bytes so no
newline translation or encoding locale can alter a single byte.
"""
import os
from pathlib import Path

ENTRY = "Search Returns Confessions (support tickets public, names and all)"
ENTRY_BYTES = ENTRY.encode("utf-8")
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def output_dir() -> Path:
    """Resolve the output directory, treating empty env as unset."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)


def write_entry(directory: Path) -> Path:
    """Create *directory* if needed and write the frozen entry bytes.

    Returns the path written. write_bytes truncates any stale longer
    entry.txt from a previous run, so the file always holds exactly
    ENTRY_BYTES with no trailing newline.
    """
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / ENTRY_FILENAME
    target.write_bytes(ENTRY_BYTES)
    return target


def main() -> None:
    write_entry(output_dir())


if __name__ == "__main__":
    main()
