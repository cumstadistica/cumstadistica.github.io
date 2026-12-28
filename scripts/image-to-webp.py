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

    repo_root_result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        check=True,
        capture_output=True,
        text=True,
    )
    repo_root = Path(repo_root_result.stdout.strip()).resolve()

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
        repo_source = source.resolve().relative_to(repo_root)
        tracked = subprocess.run(
            ["git", "ls-files", "--error-unmatch", "--", str(repo_source)],
            capture_output=True,
        )
        if tracked.returncode == 0:
            subprocess.run(
                ["git", "rm", "--force", "--quiet", "--", str(repo_source)], check=True
            )
        else:
            source.unlink()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
