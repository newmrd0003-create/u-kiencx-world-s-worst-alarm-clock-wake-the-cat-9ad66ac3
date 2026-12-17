"""World's Worst Alarm Clock: Wake the Cat.

Writes the bundled 1024x1024 PNG illustration (no text) to the
make.fun output directory. Standard library only.
"""

import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry-source.png"
    data = source.read_bytes()
    if len(data) > 1024 * 1024:
        raise ValueError("entry-source.png exceeds 1 MiB")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
