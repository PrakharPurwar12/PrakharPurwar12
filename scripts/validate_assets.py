"""
Validates source-of-truth JSON files, SVG XML well-formedness, README local asset links,
metric sanity (no zeroed-out metrics), and absence of exposed secrets.
"""

import json
import os
import re
import sys
import xml.etree.ElementTree as ET

REQUIRED_JSON = [
    os.path.join("data", "profile.json"),
    os.path.join("data", "projects.json"),
    os.path.join("data", "certifications.json"),
]

SECRET_PATTERNS = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"gsk_[A-Za-z0-9]{20,}"),
    re.compile(r"AIza[0-9A-Za-z\-_]{25,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
]


def main() -> None:
    errors: list[str] = []

    # 1. Validate JSON files & metric sanity
    for path in REQUIRED_JSON:
        if not os.path.exists(path):
            errors.append(f"Missing JSON file: {path}")
            continue
        try:
            with open(path, "r", encoding="utf-8") as f:
                json.load(f)
        except Exception as exc:
            errors.append(f"Invalid JSON in {path}: {exc}")

    with open(os.path.join("data", "profile.json"), "r", encoding="utf-8") as f:
        profile = json.load(f)
    if profile["auto"]["github"]["public_repos"] <= 0:
        errors.append("github.public_repos must be > 0")
    if profile["auto"]["leetcode"]["total_solved"] <= 0:
        errors.append("leetcode.total_solved must be > 0")

    # 2. Validate all SVG files in assets/
    for fname in sorted(os.listdir("assets")):
        if fname.endswith(".svg"):
            fpath = os.path.join("assets", fname)
            try:
                ET.parse(fpath)
            except Exception as exc:
                errors.append(f"Invalid SVG XML in {fpath}: {exc}")

    # 3. Validate local asset paths referenced in README.md
    with open("README.md", "r", encoding="utf-8") as f:
        readme = f.read()

    for ref in re.findall(r'src="\./([^"]+)"', readme):
        if not os.path.exists(ref):
            errors.append(f"Missing local asset referenced in README.md: {ref}")

    # 4. Scan repo files for accidental secrets
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d != ".git"]
        for fname in files:
            if fname.endswith((".png", ".jpg", ".jpeg")):
                continue
            fpath = os.path.join(root, fname)
            with open(fpath, "r", encoding="utf-8", errors="ignore") as fh:
                content = fh.read()
            for pat in SECRET_PATTERNS:
                if pat.search(content):
                    errors.append(f"Potential secret pattern found in {fpath}")

    if errors:
        for err in errors:
            print(f"[validate_assets] FAIL: {err}")
        sys.exit(1)

    print("[validate_assets] PASS: JSON, SVGs, local assets, metrics, and secret scan all clean.")


if __name__ == "__main__":
    main()
