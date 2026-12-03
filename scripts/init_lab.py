import argparse
from pathlib import Path, PurePosixPath

from check_catalog import ROOT, load_catalog

TEMPLATE = ROOT / "templates/python-lab"
SCAFFOLD_FILES = (
    ".env.example",
    "DESIGN.md",
    "EXPERIMENTS.md",
    "main.py",
    "pyproject.toml",
    "tests/test_main.py",
)


def initialize_lab(target: Path) -> int:
    pending: dict[Path, bytes] = {}
    for relative in SCAFFOLD_FILES:
        destination = target / relative
        if not destination.resolve().is_relative_to(target):
            raise ValueError(f"Destination is outside the experiment: {relative}")
        if destination.is_file():
            continue
        if destination.exists() or destination.is_symlink():
            raise ValueError(f"Destination must be a file: {relative}")
        if destination.parent.exists() and not destination.parent.is_dir():
            raise ValueError(f"Destination parent must be a directory: {relative}")

        source = TEMPLATE / relative
        if source.resolve() != source or not source.is_file():
            raise ValueError(f"Missing or invalid template file: {relative}")
        data = source.read_bytes()
        if relative == "pyproject.toml":
            name = f"lab-{target.name}".encode("utf-8")
            data = data.replace(b"agent-lab-template", name, 1)
        pending[destination] = data

    created = 0
    for destination, data in pending.items():
        destination.parent.mkdir(parents=True, exist_ok=True)
        try:
            with destination.open("xb") as file:
                file.write(data)
        except FileExistsError:
            if not destination.is_file():
                raise
        else:
            created += 1
    return created


def main() -> None:
    parser = argparse.ArgumentParser(description="Initialize a catalogued experiment.")
    parser.add_argument("path", help="Experiment path relative to the repository root")
    args = parser.parse_args()
    path = PurePosixPath(args.path.replace("\\", "/")).as_posix()
    try:
        target = load_catalog(ROOT).get(path)
    except (OSError, ValueError, RuntimeError) as error:
        parser.error(f"catalog.json: {error}")
    if target is None:
        parser.error(f"Choose a catalogued experiment: {args.path}")
    try:
        created = initialize_lab(target)
    except (OSError, ValueError, RuntimeError) as error:
        parser.error(str(error))
    print(f"Template ready for {path}. Files created: {created}.")


if __name__ == "__main__":
    main()
