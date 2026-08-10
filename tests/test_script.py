import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import script


class ExportHighlightTests(unittest.TestCase):
    def test_creates_note_with_spaces_and_unicode(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch.dict(os.environ, {script.VAULT_ENV_VAR: tmp}, clear=False):
                rc = script.main(
                    [
                        "Paper with spaces.pdf",
                        "/tmp/Paper with spaces.pdf",
                        "0",
                        "Caffè — selected text",
                        "nota ✓",
                    ]
                )

            self.assertEqual(rc, 0)
            note = Path(tmp) / "Ref. Paper with spaces.md"
            self.assertEqual(note.read_text(encoding="utf-8"), "1 Caffè — selected text nota ✓\n\n")

    def test_appends_to_existing_note(self):
        with tempfile.TemporaryDirectory() as tmp:
            note = Path(tmp) / "Ref. Paper.md"
            note.write_text("existing\n\n", encoding="utf-8")
            with patch.dict(os.environ, {script.VAULT_ENV_VAR: tmp}, clear=False):
                rc = script.main(["Paper.pdf", "/tmp/Paper.pdf", "2", "second", "comment"])

            self.assertEqual(rc, 0)
            self.assertEqual(note.read_text(encoding="utf-8"), "existing\n\n3 second comment\n\n")

    def test_requires_exactly_five_arguments(self):
        self.assertEqual(script.main(["too", "few"]), 2)

    def test_rejects_invalid_page_number(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch.dict(os.environ, {script.VAULT_ENV_VAR: tmp}, clear=False):
                self.assertEqual(
                    script.main(["Paper.pdf", "/tmp/Paper.pdf", "not-a-page", "text", ""]),
                    2,
                )

    def test_rejects_missing_vault(self):
        missing = Path(tempfile.gettempdir()) / "sioyek-extension-missing-vault"
        with patch.dict(os.environ, {script.VAULT_ENV_VAR: str(missing)}, clear=False):
            self.assertEqual(
                script.main(["Paper.pdf", "/tmp/Paper.pdf", "0", "text", ""]),
                1,
            )

    def test_uses_document_path_when_file_name_is_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch.dict(os.environ, {script.VAULT_ENV_VAR: tmp}, clear=False):
                rc = script.main(["", "/tmp/Fallback.pdf", "0", "text", ""])

            self.assertEqual(rc, 0)
            self.assertTrue((Path(tmp) / "Ref. Fallback.md").exists())


if __name__ == "__main__":
    unittest.main()
