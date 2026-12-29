import io
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from PIL import Image
from scripts import render_previews as previews


class PreviewTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.before = root / "before"
        self.after = root / "after"
        self.output = root / "preview.png"
        self.before.mkdir()
        self.after.mkdir()

    def test_empty_inputs(self):
        err = io.StringIO()
        with redirect_stderr(err):
            self.assertEqual(previews.main(self.before, self.after, self.output), 1)
        self.assertIn("No SVG icons", err.getvalue())
        self.assertFalse(self.output.exists())

    def test_added_removed_and_shared_icons(self):
        for folder, name in [(self.before, "b"), (self.after, "a"), (self.before, "c"), (self.after, "c")]:
            (folder / f"{name}.svg").touch()
        with patch.object(previews, "rasterize", side_effect=lambda path, size: Image.new("RGBA", (size, size), "red")) as raster:
            self.assertEqual(previews.main(self.before, self.after, self.output), 0)
        self.assertEqual([call.args[0].name for call in raster.call_args_list[::12]], ["a.svg", "b.svg", "c.svg", "c.svg"])
        with Image.open(self.output) as sheet:
            row = max(previews.SIZES) + 2 * previews.GAP
            self.assertEqual(sheet.height, previews.HEADER + 3 * row)
            x = previews.LABEL_WIDTH + previews.GAP
            y = previews.HEADER + row - previews.GAP - 1
            self.assertEqual(sheet.getpixel((x, y)), (255, 255, 255))
            self.assertEqual(sheet.getpixel((x, y + row)), (255, 0, 0))
