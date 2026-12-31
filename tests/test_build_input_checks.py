"""The generator refuses bad tokens and registry entries, and names the entry that is wrong."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts import build
from scripts.build import GEOMETRY, REGISTRY, SURFACES, outputs, render_icon

ENTRY = {"role": "driver", "language": "python", "status": "approved"}


class RegistryEntryTests(unittest.TestCase):
    def assert_entry_error(self, entry: dict[str, str], message: str) -> None:
        with patch.dict(REGISTRY, {"new-repo": entry}), self.assertRaisesRegex(ValueError, message):
            outputs()

    def test_a_valid_entry_is_accepted(self):
        # The cases below change one field of this entry, so it must be valid itself.
        with patch.dict(REGISTRY, {"new-repo": ENTRY}):
            self.assertIn(ROOT / "dist/icons/new-repo.svg", outputs())

    def test_unknown_values_name_the_entry(self):
        for field, value, message in (
            ("role", "drver", "^unknown role 'drver' for new-repo$"),
            ("language", "pyton", "^unknown language token for new-repo$"),
            ("status", "aproved", "^unknown review status for new-repo$"),
        ):
            with self.subTest(field=field):
                self.assert_entry_error({**ENTRY, field: value}, message)

    def test_missing_fields_name_the_entry_and_the_field(self):
        for field in ENTRY:
            with self.subTest(field=field):
                entry = {key: value for key, value in ENTRY.items() if key != field}
                self.assert_entry_error(entry, f"^missing {field} for new-repo$")

    def test_a_name_cannot_be_both_a_repository_and_a_surface(self):
        name = next(iter(SURFACES))
        with patch.dict(REGISTRY, {name: SURFACES[name]}), self.assertRaisesRegex(ValueError, "names must be distinct"):
            outputs()


class RenderIconInputTests(unittest.TestCase):
    def test_bad_arguments_are_refused(self):
        for arguments, message in (
            (("drver", "currentColor", "sample"), "invalid role or identifier"),
            (("driver", "currentColor", "Not a key"), "invalid role or identifier"),
            (("driver", "currentColor", "sample", "aproved"), "invalid review status"),
            (("driver", "#FFF", "sample"), "invalid color"),
        ):
            with self.subTest(arguments=arguments), self.assertRaisesRegex(ValueError, f"^{message}$"):
                render_icon(*arguments)


class GeometryTokenTests(unittest.TestCase):
    def test_an_unexpected_geometry_file_stops_the_build(self):
        for field, value in (("design_id", "another-design"), ("view_box", [0, 0, 32, 32])):
            # If the check were lost, main() would stop at the patched outputs() instead of writing files.
            with (
                self.subTest(field=field),
                patch.dict(GEOMETRY, {field: value}),
                patch.object(build, "outputs", side_effect=AssertionError("the geometry check did not run")),
                self.assertRaisesRegex(ValueError, "^unexpected geometry token$"),
            ):
                build.main()


if __name__ == "__main__":
    unittest.main()
