"""The legibility study knows which icons have no white mark, and copes with nothing left to compare."""
from __future__ import annotations

import contextlib
import io
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts import legibility_study as study
from scripts.build import COLORS, KNOCKOUT_ROLES, REGISTRY, SURFACES

# White on Go cyan is below 3:1, so a painted mark in this color is worth a proposal.
LOW_CONTRAST = {**REGISTRY["cubrid-benchmark"], "language": "go"}


class LegibilityStudyTests(unittest.TestCase):
    def test_contrast_table_marks_every_icon_without_a_white_mark(self):
        table = study.contrast_table()
        for name, meta in {**REGISTRY, **SURFACES}.items():
            with self.subTest(icon=name):
                unmarked = meta["role"] in {"driver", "orm"} | KNOCKOUT_ROLES
                self.assertIn(f"`{name}`", table)
                self.assertEqual(f"`{name}` (no white mark)" in table, unmarked)

    def test_proposals_are_only_for_icons_that_they_change(self):
        with patch.dict(REGISTRY, {"cubrid-benchmark": LOW_CONTRAST}):
            self.assertEqual(study.proposal_targets(), ["cubrid-benchmark"])
            self.assertIn(study.keyline_color(COLORS["go"]), study.proposed_icon("cubrid-benchmark"))

    def test_the_comparison_is_skipped_when_no_icon_is_left(self):
        with TemporaryDirectory() as folder:
            out = Path(folder)
            stdout = io.StringIO()
            with (
                patch.object(study, "sheet"),
                patch.object(study, "proposal_targets", return_value=[]),
                patch.object(study, "before_after", side_effect=AssertionError("nothing to compare")),
                contextlib.redirect_stdout(stdout),
            ):
                self.assertEqual(study.main(out), 0)
            self.assertEqual(len(stdout.getvalue().splitlines()), 1)
            self.assertIn("proposal-before-after.png is not written", stdout.getvalue())
            self.assertFalse((out / "proposal-before-after.png").exists())


if __name__ == "__main__":
    unittest.main()
