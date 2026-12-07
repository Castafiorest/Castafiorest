"""Validate the public profile's local image references and SVG assets."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
SVG_TAG = "{http://www.w3.org/2000/svg}svg"


def main():
    readme = README.read_text(encoding="utf-8")
    paths = set(re.findall(r'\b(?:src|srcset)="(assets/[^"\s]+)"', readme))
    if not paths:
        raise SystemExit("No local profile assets referenced in README.md")

    for relative in sorted(paths):
        path = ROOT / relative
        if not path.is_file():
            raise SystemExit(f"Missing profile asset: {relative}")
        if path.suffix == ".svg":
            try:
                root = ET.parse(path).getroot()
            except ET.ParseError as error:
                raise SystemExit(f"Invalid SVG {relative}: {error}") from error
            if root.tag != SVG_TAG:
                raise SystemExit(f"Invalid SVG root: {relative}")
        print(f"OK: {relative}")

    print(f"Validated {len(paths)} local profile assets.")


if __name__ == "__main__":
    main()
