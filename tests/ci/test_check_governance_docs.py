import tempfile
import unittest
from pathlib import Path
from scripts.ci.check_governance_docs import check_internal_links, check_required_files

class GovernanceDocsCheckerTests(unittest.TestCase):
    def test_required_files_pass_when_present(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            names = ("README.md", "docs/UNIFIED_SCOPE_3_WORKSTREAMS_2026-12-05.md",
                "docs/UNIFIED_ECOSYSTEM_MASTER_PLAN.md", "docs/TASK_REGISTER.md",
                "docs/DECISION_REGISTER.md", "docs/SOURCE_DOCUMENT_CATALOG.md", "archive/README.md")
            for relative in names:
                target = root / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("# Present\n", encoding="utf-8")
            self.assertEqual(check_required_files(root), [])

    def test_required_files_fail_when_missing(self):
        with tempfile.TemporaryDirectory() as directory:
            errors = check_required_files(Path(directory))
            self.assertEqual(len(errors), 7)
            self.assertTrue(any("README.md" in error for error in errors))

    def test_internal_link_and_anchor_pass(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "README.md").write_text("[guide](docs/guide.md#valid-heading)\n", encoding="utf-8")
            (root / "docs/guide.md").write_text("# Valid heading\n\nContent.\n", encoding="utf-8")
            self.assertEqual(check_internal_links(root), [])

    def test_root_relative_file_and_anchor_pass(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "README.md").write_text(
                "[guide](/docs/guide.md#valid-heading)\\n", encoding="utf-8"
            )
            (root / "docs/guide.md").write_text("# Valid heading\\n", encoding="utf-8")
            self.assertEqual(check_internal_links(root), [])

    def test_root_relative_traversal_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "repository"
            root.mkdir()
            (root / "README.md").write_text("[escape](/../outside.md)\\n", encoding="utf-8")
            (root.parent / "outside.md").write_text("outside\\n", encoding="utf-8")
            errors = check_internal_links(root)
            self.assertEqual(len(errors), 1)
            self.assertIn("link escapes repository", errors[0])

    def test_missing_file_and_anchor_fail(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text("[missing](missing.md) and [bad anchor](guide.md#absent)\n", encoding="utf-8")
            (root / "guide.md").write_text("# Present\n", encoding="utf-8")
            errors = check_internal_links(root)
            self.assertEqual(len(errors), 2)
            self.assertTrue(any("missing target" in error for error in errors))
            self.assertTrue(any("missing anchor" in error for error in errors))

    def test_existing_directory_link_is_valid_without_index_file(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text("[archive](archive/)\n", encoding="utf-8")
            (root / "archive").mkdir()
            (root / "archive" / "snapshot.txt").write_text("historical\n", encoding="utf-8")
            self.assertEqual(check_internal_links(root), [])

    def test_links_inside_inline_code_are_ignored(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text(
                "`[guide](does-not-exist.md)` and ``[sample](also-missing.md)`` "
                "and [real guide](guide.md)\n",
                encoding="utf-8",
            )
            (root / "guide.md").write_text("# Guide\n", encoding="utf-8")
            self.assertEqual(check_internal_links(root), [])

    def test_inline_code_closer_after_literal_backslash_is_recognized(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text(
                "`[example](missing.md)\\` and [real](guide.md)\n",
                encoding="utf-8",
            )
            (root / "guide.md").write_text("# Guide\n", encoding="utf-8")
            self.assertEqual(check_internal_links(root), [])

    def test_links_inside_fenced_code_are_ignored(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            fence = chr(96) * 3
            (root / "README.md").write_text(fence + "md\n[example](not-a-real-file.md)\n" + fence + "\n", encoding="utf-8")
            self.assertEqual(check_internal_links(root), [])

if __name__ == "__main__":
    unittest.main()
