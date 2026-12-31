"""The approved Python icons draw the shared white-mark treatment (issue #54), not the retired treatment of issue #38."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.build import COLORS, REGISTRY, TREATMENTS, outputs, render_icon

PYTHON = ("cubrid-cookbook-python", "cubrid-mcp-server", "pycubrid", "sqlalchemy-cubrid")
# The dark mark and the ochre keyline of the retired `t3-ochre-keyline` treatment.
RETIRED_INKS = ("#40350F", "#8C7520")


def body(svg_text: str) -> list[str]:
    """The drawing below the title and description."""
    return [ElementTree.tostring(node, encoding="unicode") for node in list(ElementTree.fromstring(svg_text))[2:]]


class PythonIconTests(unittest.TestCase):
    def test_every_python_repository_is_covered(self):
        self.assertEqual(sorted(name for name, meta in REGISTRY.items() if meta["language"] == "python"), sorted(PYTHON))

    def test_promoted_python_icons_use_the_shared_treatment(self):
        # Maintainer decision on 2026-10-27 (issue #54): the Python icons drop the
        # 2026-10-25 T3 treatment and draw white marks on a bare cube like every other
        # language, so only the color attribute differs.
        self.assertNotIn(COLORS["python"], TREATMENTS)
        generated = outputs()
        for name in PYTHON:
            meta = REGISTRY[name]
            with self.subTest(icon=name):
                promoted = generated[ROOT / "dist/icons" / f"{name}.svg"]
                shared = render_icon(meta["role"], COLORS["typescript"], name, meta["status"])
                self.assertEqual(ElementTree.fromstring(promoted).get("color"), "#FFD43B")
                self.assertEqual(body(promoted), body(shared))
                for ink in (*RETIRED_INKS, "-outside"):  # No dark marks, keyline or keyline clip.
                    self.assertNotIn(ink, promoted)

    def test_a_mark_color_is_refused_for_roles_with_cut_out_details(self):
        dark_ink = RETIRED_INKS[0]
        treatment = {"mark": dark_ink, "keyline": None, "keyline_width": 0}
        with patch.dict(TREATMENTS, {COLORS["python"]: treatment}):
            for role in ("driver", "orm", "mcp", "cookbook", "operator"):
                with self.subTest(role=role), self.assertRaisesRegex(ValueError, f"mark color to {role}: .* cut out"):
                    render_icon(role, COLORS["python"], "sample")
            for role in ("benchmark", "showcase", "docs", "community"):
                with self.subTest(role=role):
                    *cube, mark = body(render_icon(role, COLORS["python"], "sample"))
                    self.assertIn(dark_ink, mark)
                    self.assertNotIn("#fff", mark)
                    self.assertNotIn(dark_ink, "".join(cube))


if __name__ == "__main__":
    unittest.main()
