from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.build import REGISTRY, SURFACES

FENCE = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
LINK = re.compile(r"\]\(([^)\s]+)\)|\bsrc=\"([^\"]+)\"")
ICON_PATH = re.compile(r"\b(dist|studies)/icons/([a-z0-9-]+)\.svg")


def markdown_files() -> list[Path]:
    return sorted(
        p
        for p in ROOT.rglob("*.md")
        if not any(part.startswith(".") for part in p.relative_to(ROOT).parts)
    )


def prose(path: Path) -> str:
    return FENCE.sub("", path.read_text(encoding="utf-8"))


class DocumentationConsistencyTests(unittest.TestCase):
    def test_relative_links_resolve(self):
        for path in markdown_files():
            for match in LINK.finditer(prose(path)):
                target = (match.group(1) or match.group(2)).split("#", 1)[0]
                if not target or re.match(r"[a-z][a-z0-9+.-]*:", target):
                    continue
                with self.subTest(file=str(path.relative_to(ROOT)), link=target):
                    self.assertTrue((path.parent / target).exists())

    def test_icon_paths_in_docs_match_registry_status(self):
        # Guides link to the registry for status; any icon path they do name
        # must agree with it (dist/ for approved, studies/ for pending).
        statuses = {name: meta["status"] for name, meta in {**REGISTRY, **SURFACES}.items()}
        for path in markdown_files():
            for directory, name in ICON_PATH.findall(prose(path)):
                with self.subTest(file=str(path.relative_to(ROOT)), icon=f"{directory}/{name}"):
                    self.assertIn(name, statuses)
                    expected = "dist" if statuses[name] == "approved" else "studies"
                    self.assertEqual(directory, expected)

    def test_docs_tables_match_registry_role_and_language(self):
        registry = json.loads(
            (ROOT / "registry" / "repositories.json").read_text(encoding="utf-8")
        )["repositories"]
        tables = [
            (ROOT / "docs" / "ICON_GALLERY.md", "| Role | Repository | Language token |", 0, 1, 2),
            (ROOT / "docs" / "REPOSITORY_ICON_USAGE.md", "| Repository | Role | Language |", 1, 0, 2),
        ]
        for path, header, role_col, repo_col, lang_col in tables:
            lines = prose(path).splitlines()
            start = next(i for i, line in enumerate(lines) if line.strip().startswith(header))
            rows: dict[str, tuple[str, str]] = {}
            for line in lines[start + 2 :]:
                if not line.strip().startswith("|"):
                    break
                cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
                if len(cells) > max(role_col, repo_col, lang_col):
                    rows[cells[repo_col]] = (cells[role_col], cells[lang_col])
            for repo, meta in registry.items():
                with self.subTest(file=str(path.relative_to(ROOT)), repository=repo):
                    self.assertIn(repo, rows, f"{path}: missing repository {repo}")
                    role, language = rows[repo]
                    self.assertEqual(role.lower(), meta["role"].lower(), f"{path}: {repo} role")
                    self.assertEqual(language.lower(), meta["language"].lower(), f"{path}: {repo} language")

    def test_gallery_shows_every_approved_icon(self):
        gallery = (ROOT / "docs" / "ICON_GALLERY.md").read_text(encoding="utf-8")
        for name, meta in {**REGISTRY, **SURFACES}.items():
            if meta["status"] == "approved":
                with self.subTest(icon=name):
                    self.assertIn(f"../dist/icons/{name}.svg", gallery)

    def test_repository_role_and_language_match_gallery(self):
        self._assert_repository_table_matches_registry(
            "docs/ICON_GALLERY.md",
            repository_column=1,
            role_column=0,
            language_column=2,
        )

    def test_repository_role_and_language_match_usage_guide(self):
        self._assert_repository_table_matches_registry(
            "docs/REPOSITORY_ICON_USAGE.md",
            repository_column=0,
            role_column=1,
            language_column=2,
        )

    def _assert_repository_table_matches_registry(
        self, relative_path, repository_column, role_column, language_column
    ):
        path = ROOT / relative_path
        content = path.read_text(encoding="utf-8")

        expected = {
            name: (meta["role"], meta["language"])
            for name, meta in REGISTRY.items()
        }

        role_labels = {
            "driver": "Driver",
            "orm": "ORM",
            "mcp": "MCP",
            "cookbook": "Cookbook",
            "benchmark": "Benchmark",
            "operator": "Operator",
            "showcase": "Showcase",
        }
        language_labels = {
            "python": "Python",
            "typescript": "TypeScript",
            "go": "Go",
            "rust": "Rust",
            "neutral": "Neutral",
        }
        documented = []

        for line in content.splitlines():
            if not line.strip().startswith("|"):
                continue

            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            required_column = max(repository_column, role_column, language_column)

            if len(cells) <= required_column:
                continue

            repository_match = re.fullmatch(
                r"`([^`]+)`", cells[repository_column]
            )
            if not repository_match:
                continue

            repository = repository_match.group(1)
            role = cells[role_column]
            language = cells[language_column]
            documented.append(repository)

            with self.subTest(file=relative_path, repository=repository):
                self.assertIn(repository, expected)

                if repository not in expected:
                    continue

                expected_role, expected_language = expected[repository]

                self.assertEqual(
                    role,
                    role_labels[expected_role],
                )
                self.assertEqual(language, language_labels[expected_language])

        self.assertEqual(len(documented), len(set(documented)))
        self.assertEqual(set(documented), set(expected))

if __name__ == "__main__":
    unittest.main()
