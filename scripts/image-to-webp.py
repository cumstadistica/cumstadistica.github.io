from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def main() -> int:
    for argument in sys.argv[1:]:
        source = Path(argument)
        if not source.is_file():
            continue

        destination = source.with_suffix(".webp")
        print(f"Converting {source} to WebP...")
        subprocess.run(
            ["cwebp", "-q", "80", str(source), "-o", str(destination), "-quiet"],
            check=True,
        )
        subprocess.run(["git", "add", str(destination)], check=True)
        subprocess.run(["git", "rm", "--force", "--quiet", str(source)], check=True)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
