"""
Project: C++ Stack-Based Text Editor
Author: Ercument Cavusoglu

Automated functional tests for the text editor.
"""

import os
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

EXECUTABLE = ROOT / (
    "text_editor.exe" if os.name == "nt"
    else "text_editor"
)


class TextEditorTests(unittest.TestCase):

    def run_editor(self, commands):
        with tempfile.TemporaryDirectory() as directory:
            output_file = Path(directory) / "output.txt"

            commands = commands + [
                f"5 {output_file}"
            ]

            result = subprocess.run(
                [str(EXECUTABLE)],
                input="\n".join(commands) + "\n",
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=10,
                check=True
            )

            self.assertTrue(output_file.exists())

            content = output_file.read_text(
                encoding="utf-8"
            )

            return result, content

    def test_append(self):
        result, content = self.run_editor([
            "1 Hello",
            "1 World"
        ])

        self.assertEqual(content, "HelloWorld")

    def test_append_with_spaces(self):
        result, content = self.run_editor([
            "1 Hello World"
        ])

        self.assertEqual(content, "Hello World")

    def test_delete(self):
        result, content = self.run_editor([
            "1 HelloWorld",
            "2 5"
        ])

        self.assertEqual(content, "Hello")

    def test_delete_all(self):
        result, content = self.run_editor([
            "1 Hello",
            "2 5"
        ])

        self.assertEqual(content, "")

    def test_print(self):
        result, content = self.run_editor([
            "1 HelloWorld",
            "3 5"
        ])

        self.assertIn(
            "Enter command: Hello\n",
            result.stdout
        )

        self.assertEqual(content, "HelloWorld")

    def test_undo_append(self):
        result, content = self.run_editor([
            "1 Hello",
            "1 World",
            "4"
        ])

        self.assertEqual(content, "Hello")

    def test_undo_delete(self):
        result, content = self.run_editor([
            "1 HelloWorld",
            "2 5",
            "4"
        ])

        self.assertEqual(content, "HelloWorld")

    def test_multiple_undo(self):
        result, content = self.run_editor([
            "1 A",
            "1 B",
            "1 C",
            "4",
            "4"
        ])

        self.assertEqual(content, "A")

    def test_empty_history(self):
        result, content = self.run_editor([
            "4"
        ])

        self.assertIn(
            "No previous state available",
            result.stderr
        )

        self.assertEqual(content, "")

    def test_negative_delete_count(self):
        result, content = self.run_editor([
            "1 Hello",
            "2 -1"
        ])

        self.assertIn(
            "Invalid deletion count",
            result.stderr
        )

        self.assertEqual(content, "Hello")

    def test_excessive_delete_count(self):
        result, content = self.run_editor([
            "1 Hello",
            "2 100"
        ])

        self.assertIn(
            "Invalid deletion count",
            result.stderr
        )

        self.assertEqual(content, "Hello")

    def test_invalid_print_count(self):
        result, content = self.run_editor([
            "1 Hello",
            "3 100"
        ])

        self.assertIn(
            "Invalid print count",
            result.stderr
        )

        self.assertEqual(content, "Hello")

    def test_unknown_command(self):
        result, content = self.run_editor([
            "99"
        ])

        self.assertIn(
            "Unknown command",
            result.stderr
        )

    def test_invalid_command(self):
        result, content = self.run_editor([
            "invalid"
        ])

        self.assertIn(
            "Invalid command",
            result.stderr
        )

    def test_empty_append(self):
        result, content = self.run_editor([
            "1"
        ])

        self.assertIn(
            "Text cannot be empty",
            result.stderr
        )

        self.assertEqual(content, "")

    def test_file_saving(self):
        result, content = self.run_editor([
            "1 File persistence test"
        ])

        self.assertEqual(
            content,
            "File persistence test"
        )

        self.assertIn(
            "File saved successfully",
            result.stdout
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
