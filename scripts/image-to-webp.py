from __future__ import annotations

import subprocess
import sys
from shutil import which
from pathlib import Path


def main() -> int:
    sources: list[Path] = []
    for argument in sys.argv[1:]:
        path = Path(argument)
        if path.is_dir():
            sources.extend(
                candidate
                for candidate in path.rglob("*")
                if candidate.is_file() and candidate.suffix.lower() in {".png", ".jpg", ".jpeg"}
            )
        elif path.is_file():
            sources.append(path)

    for source in sources:
        destination = source.with_suffix(".webp")
        print(f"Converting {source} to WebP...")
        if which("cwebp") is None:
            print("cwebp was not found. Install Google's WebP tools and add cwebp to PATH.", file=sys.stderr)
            return 1
        subprocess.run(
            ["cwebp", "-q", "80", str(source), "-o", str(destination), "-quiet"],
            check=True,
        )
        subprocess.run(["git", "add", str(destination)], check=True)
        subprocess.run(["git", "rm", "--force", "--quiet", str(source)], check=True)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
