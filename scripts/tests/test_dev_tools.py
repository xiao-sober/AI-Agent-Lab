import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT = "01-foundations/01-llm-api"
TEMPLATE_FILES = {
    ".env.example",
    "DESIGN.md",
    "EXPERIMENTS.md",
    "main.py",
    "pyproject.toml",
    "tests/test_main.py",
}


class DevToolsTest(unittest.TestCase):
    def setUp(self) -> None:
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.target = self.root / EXPERIMENT
        self.target.mkdir(parents=True)
        self.readme = self.target / "README.md"
        self.readme.write_text("# Experiment\n", encoding="utf-8")
        self.template = self.root / "templates/python-lab"
        for relative in TEMPLATE_FILES:
            destination = self.template / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / "templates/python-lab" / relative, destination)
        scripts = self.root / "scripts"
        scripts.mkdir()
        for filename in ("check_catalog.py", "init_lab.py"):
            shutil.copyfile(ROOT / "scripts" / filename, scripts / filename)

        self.item = {
            "id": "01.01",
            "path": EXPERIMENT,
            "title": "llm-api",
            "goal": "Synthetic fixture",
            "status": "planned",
        }
        self.write_catalog([self.item])

    def write_catalog(self, items: list[dict[str, str]]) -> None:
        (self.root / "catalog.json").write_text(
            json.dumps({"schema_version": 1, "experiments": items}), encoding="utf-8"
        )

    def run_python(self, *args: str, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, *args],
            cwd=self.root if cwd is None else cwd,
            capture_output=True,
            text=True,
            timeout=30,
        )

    def test_repository_catalog(self) -> None:
        result = self.run_python("scripts/check_catalog.py", cwd=ROOT)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_catalog_rejects_invalid_entries_with_optimization(self) -> None:
        cases = (
            ([self.item, self.item], "Duplicate experiment id"),
            ([self.item, dict(self.item, id="01.02")], "Duplicate experiment path"),
            ([dict(self.item, path=f"../{EXPERIMENT}")], "invalid repository-relative path"),
            ([dict(self.item, path="missing")], "expected a README.md"),
            ([dict(self.item, title=" ")], "title must be a non-empty string"),
            ([dict(self.item, status="unknown")], "invalid status"),
        )
        for items, error in cases:
            with self.subTest(error=error):
                self.write_catalog(items)
                result = self.run_python("-O", "scripts/check_catalog.py")
                self.assertEqual(result.returncode, 1)
                self.assertIn(error, result.stderr)

    def test_scaffold_smoke_and_repeat_initialization(self) -> None:
        for relative in (".env", ".env.local", ".venv/probe", "uv.lock", "results/raw/probe"):
            file = self.template / relative
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text("local fixture", encoding="utf-8")

        windows_path = ".\\" + EXPERIMENT.replace("/", "\\")
        result = self.run_python("scripts/init_lab.py", windows_path)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            {file.relative_to(self.target).as_posix() for file in self.target.rglob("*") if file.is_file()},
            {"README.md", *TEMPLATE_FILES},
        )
        pyproject = (self.target / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn('name = "lab-01-llm-api"', pyproject)

        entry = self.run_python("main.py", cwd=self.target)
        self.assertEqual(entry.returncode, 0, entry.stderr)
        self.assertIn("Lab scaffold ready", entry.stdout)
        for project in (self.template, self.target):
            suite = self.run_python("-m", "unittest", "discover", "-s", "tests", cwd=project)
            self.assertEqual(suite.returncode, 0, suite.stderr)
            self.assertIn("Ran 1 test", suite.stderr)

        design = self.target / "DESIGN.md"
        design.write_text("Edited locally", encoding="utf-8")
        (self.target / "EXPERIMENTS.md").unlink()
        result = self.run_python("scripts/init_lab.py", EXPERIMENT)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Files created: 1", result.stdout)
        self.assertEqual(design.read_text(encoding="utf-8"), "Edited locally")
        self.assertEqual(self.readme.read_text(encoding="utf-8"), "# Experiment\n")

        result = self.run_python("scripts/init_lab.py", EXPERIMENT)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Files created: 0", result.stdout)

    def test_init_rejects_uncatalogued_path(self) -> None:
        result = self.run_python("scripts/init_lab.py", f"../{EXPERIMENT}")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Choose a catalogued experiment", result.stderr)
        self.assertEqual(list(self.target.iterdir()), [self.readme])

    def test_init_reports_collision_before_copying_files(self) -> None:
        (self.target / "tests").write_text("Existing file", encoding="utf-8")
        result = self.run_python("scripts/init_lab.py", EXPERIMENT)
        self.assertEqual(result.returncode, 2)
        self.assertIn("tests/test_main.py", result.stderr)
        self.assertFalse((self.target / "main.py").exists())
