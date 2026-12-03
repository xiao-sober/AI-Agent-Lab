import json
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
STATUSES = {"planned", "in-progress", "implemented", "evaluated"}
REQUIRED_FIELDS = ("id", "path", "title", "goal", "status")


def load_catalog(root: Path) -> dict[str, Path]:
    catalog = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    if not isinstance(catalog, dict) or type(catalog.get("schema_version")) is not int:
        raise ValueError("schema_version must be an integer")
    if catalog["schema_version"] != 1:
        raise ValueError(f"Unsupported schema_version: {catalog['schema_version']}")
    items = catalog.get("experiments")
    if not isinstance(items, list) or not items:
        raise ValueError("experiments must be a non-empty array")

    ids: set[str] = set()
    targets: dict[str, Path] = {}
    resolved_targets: set[Path] = set()
    for index, item in enumerate(items, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"Experiment {index} must be an object")
        for field in REQUIRED_FIELDS:
            value = item.get(field)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"Experiment {index}: {field} must be a non-empty string")

        experiment_id = item["id"]
        path = item["path"]
        relative = PurePosixPath(path)
        if (
            relative.is_absolute()
            or relative.as_posix() != path
            or not relative.parts
            or ".." in relative.parts
            or "\\" in path
            or ":" in path
        ):
            raise ValueError(f"{experiment_id}: invalid repository-relative path {path!r}")

        target = (root / path).resolve()
        if experiment_id in ids:
            raise ValueError(f"Duplicate experiment id: {experiment_id}")
        if path in targets or target in resolved_targets:
            raise ValueError(f"Duplicate experiment path: {path}")
        if target == root or not target.is_relative_to(root) or not (target / "README.md").is_file():
            raise ValueError(f"{experiment_id}: expected a README.md in {path}")
        if item["status"] not in STATUSES:
            raise ValueError(f"{experiment_id}: invalid status {item['status']!r}")

        ids.add(experiment_id)
        targets[path] = target
        resolved_targets.add(target)

    return targets


def main() -> None:
    try:
        targets = load_catalog(ROOT)
    except (OSError, ValueError, RuntimeError) as error:
        raise SystemExit(f"catalog.json: {error}") from None
    print(f"Validated {len(targets)} experiments.")


if __name__ == "__main__":
    main()
