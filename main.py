"""Cold Tile Bargain: one sentence about the lie told every morning.

It writes that one sentence, and nothing more, to entry.txt in the
output directory, using only the standard library and no network.
"""

import os
import shutil

SENTENCE = (
    "With my forehead pressed against the cold shower tile, I promise "
    "myself I'll be in bed by ten tonight, as if I haven't struck that "
    "exact bargain every morning for years."
)


def main() -> None:
    """Clear the output directory contents and write the entry text."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Remove only the contents: the output directory itself may be a
    # mount point in the grader and must never be removed.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
