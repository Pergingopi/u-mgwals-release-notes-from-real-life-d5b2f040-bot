#!/usr/bin/env python3
"""Release Notes From Real Life: one brutally honest changelog line.

The program writes a single changelog entry -- a fix note for the
everyday bug of a phone charger cable that only worked when propped
up at an angle by a shoe -- to ``entry.txt`` inside the output
directory given on the command line (``/output`` when no argument
is supplied).

The output is fully deterministic: every run leaves the output
directory holding exactly one file with exactly the same bytes, and
that file's mode is 0644. Only the Python 3 standard library is used.

The entry has no trailing newline on purpose: the bounty scores
entries by byte count and the smaller text wins an exact tie, so a
newline would add a byte for no benefit.
"""

import shutil
import sys
from pathlib import Path

RELEASE_LINE = (
    "Fixed: phone charger cable, which only charged at a 37-degree "
    "angle propped up by a shoe. Cable replaced; shoe kept as "
    "load-bearing infrastructure."
)

OUTPUT_NAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_MODE = 0o644


def resolve_output_dir(argv):
    """Return the output directory from the CLI, or the default."""
    if len(argv) > 1:
        return Path(argv[1])
    return Path(DEFAULT_OUTPUT_DIR)


def empty_directory(directory):
    """Remove every entry inside a directory, never the directory.

    The directory itself is never deleted, which matters when it is
    a mounted volume; nested directories are removed whole.
    """
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def prepare_output_dir(output_dir):
    """Create the output directory if needed, then empty it."""
    output_dir.mkdir(parents=True, exist_ok=True)
    empty_directory(output_dir)


def write_release_line(output_dir):
    """Write the release line into the output dir and set its mode."""
    target = output_dir / OUTPUT_NAME
    target.write_text(RELEASE_LINE, encoding="utf-8", newline="")
    target.chmod(OUTPUT_MODE)
    return target


def run(argv):
    """Prepare the output directory, then write the release line."""
    output_dir = resolve_output_dir(argv)
    prepare_output_dir(output_dir)
    return write_release_line(output_dir)


if __name__ == "__main__":
    run(sys.argv)
