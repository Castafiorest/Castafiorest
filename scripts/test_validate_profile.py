"""Regression tests for the profile asset validator (standard library only)."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

VALID_SVG = '<svg xmlns="http://www.w3.org/2000/svg"><title>Test</title></svg>'
VALIDATOR = Path(__file__).with_name("validate_profile.py")


class ProfileValidationTests(unittest.TestCase):
    def run_validator(self, readme, files):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "scripts").mkdir()
            (root / "assets").mkdir()
            shutil.copyfile(VALIDATOR, root / "scripts" / VALIDATOR.name)
            (root / "README.md").write_text(readme, encoding="utf-8")
            for relative, content in files.items():
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(root / "scripts" / VALIDATOR.name)],
                capture_output=True, text=True, check=False, timeout=10
            )

    def test_valid_picture_and_duplicate_reference(self):
        result = self.run_validator(
            '<picture><source srcset="assets/light.svg" />'
            '<img src="assets/dark.svg" /></picture>'
            '<img src="assets/dark.svg" />',
            {"assets/light.svg": VALID_SVG, "assets/dark.svg": VALID_SVG},
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Validated 2 local profile assets.", result.stdout)

    def test_missing_asset(self):
        result = self.run_validator('<img src="assets/missing.svg" />', {})
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing profile asset", result.stderr)

    def test_malformed_svg(self):
        result = self.run_validator(
            '<img src="assets/broken.svg" />', {"assets/broken.svg": "<svg"}
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Invalid SVG assets/broken.svg", result.stderr)

    def test_non_svg_xml(self):
        result = self.run_validator(
            '<img src="assets/wrong.svg" />', {"assets/wrong.svg": "<html/>"}
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Invalid SVG root", result.stderr)

    def test_no_local_assets(self):
        result = self.run_validator("# Profile", {})
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("No local profile assets", result.stderr)


if __name__ == "__main__":
    unittest.main()
