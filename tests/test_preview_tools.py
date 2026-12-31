"""The optional preview scripts name the tool that is missing instead of ending in a traceback."""
from __future__ import annotations

import importlib
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts import legibility_study, lockup_previews, render_previews

NO_PILLOW = {"PIL": None}  # Python then reports the package as not installed.
SCRIPTS = ("render_previews", "lockup_previews", "legibility_study")


class MissingToolTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        (self.folder / "icon.svg").write_text("<svg/>", encoding="utf-8")

    def runs(self):
        out = self.folder / "out"
        yield "render_previews", lambda: render_previews.main(self.folder, self.folder, out / "sheet.png")
        yield "lockup_previews", lambda: lockup_previews.main(out / "sheet.png")
        yield "legibility_study", lambda: legibility_study.main(out)

    def assert_one_line_error(self, run, tool: str) -> None:
        with self.assertRaises(SystemExit) as raised:
            run()
        # sys.exit() prints a text argument to stderr and exits with status 1.
        message = raised.exception.code
        self.assertIsInstance(message, str)
        self.assertIn(tool, message)
        self.assertNotIn("\n", message)

    def test_missing_pillow(self):
        for name, run in self.runs():
            with self.subTest(script=name), patch.dict(sys.modules, NO_PILLOW):
                self.assert_one_line_error(run, "Pillow")

    def test_missing_rsvg_convert(self):
        # A stand-in for Pillow, so that this test does not need it either.
        fake_pillow = SimpleNamespace(Image=MagicMock(), ImageDraw=MagicMock())
        missing = FileNotFoundError(2, "No such file or directory", "rsvg-convert")
        for name, run in self.runs():
            with (
                self.subTest(script=name),
                patch.dict(sys.modules, {"PIL": fake_pillow}),
                patch.object(subprocess, "run", side_effect=missing),
            ):
                self.assert_one_line_error(run, "rsvg-convert")

    def test_help_text_does_not_need_pillow(self):
        for name in SCRIPTS:
            module = importlib.import_module(f"scripts.{name}")
            code = f"import runpy, sys; sys.modules['PIL'] = None; sys.argv = [{name!r}]; runpy.run_path({module.__file__!r}, run_name='__main__')"
            with self.subTest(script=name):
                result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=ROOT)
                self.assertEqual(result.returncode, 1)
                self.assertIn(module.__doc__.strip(), result.stderr)
                self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
