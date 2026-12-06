"""Emit the One Line, 2027 competition entry from line.txt to entry.txt.

Reads the UTF-8 entry adjacent to this script and writes an identical,
world-readable (0644) copy into MAKEFUN_OUTPUT_DIR (defaulting to /output).
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt bytes deterministically into entry.txt."""
    # Resolve relative to this script so invocations from other working directories work.
    entry_source = Path(__file__).resolve().parent / "line.txt"

    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)

    entry_target = out_dir / "entry.txt"
    # Copy raw bytes rather than re-encoding text so output bytes never vary across locales.
    entry_target.write_bytes(entry_source.read_bytes())
    # Ensure world-readable permissions regardless of the runtime umask.
    entry_target.chmod(0o644)


if __name__ == "__main__":
    main()
