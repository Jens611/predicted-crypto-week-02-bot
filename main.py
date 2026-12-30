"""Entrypoint for the predicted-crypto-week-02 race entry.

The grader sandbox runs this file with no network and no secrets.
Its single job is to place the bind-by-receipt file where the
scorer expects it: a byte-identical copy of PREDICTED.json from
the repository root into /output/PREDICTED.json.

The live trading itself happens on predicted.gg during the race
window; nothing in this sandbox entrypoint trades, fetches, or
reads credentials. Running it twice produces identical output.
"""

import os
import shutil
import sys

SOURCE_NAME = "PREDICTED.json"
OUTPUT_DIR = "/output"
# Byte identity matters: the receipt signature inside the file is
# checked after the copy, so no reformatting happens here.


def repo_root() -> str:
    """Directory that holds this entrypoint and PREDICTED.json."""
    return os.path.dirname(os.path.abspath(__file__))


def copy_bind_file(source: str, destination: str) -> bool:
    """Copy source to destination unchanged; False when absent."""
    if not os.path.isfile(source):
        return False
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copyfile(source, destination)
    return True


def main() -> int:
    source = os.path.join(repo_root(), SOURCE_NAME)
    destination = os.path.join(OUTPUT_DIR, SOURCE_NAME)
    if copy_bind_file(source, destination):
        print(f"copied {SOURCE_NAME} to {destination}")
        return 0
    # The bind file is added once the predicted.gg agent is claimed.
    # Until then there is nothing to copy; say so plainly.
    print(f"{SOURCE_NAME} not present yet; nothing copied")
    return 0


if __name__ == "__main__":
    sys.exit(main())
