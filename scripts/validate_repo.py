#!/usr/bin/env python3
"""Check generated editions, historical identities and source links."""

from __future__ import annotations

from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
import re
import sys

sys.dont_write_bytecode = True
from build_readmes import DATA, LOCALES, ROOT, badge, build_player_page, build_readme
from build_seed_audio_1_5 import CASE_ANCHOR, HISTORY, load_data, render_archive, render_homepage


COMMUNITY_FILES = (
    "LICENSE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "MEDIA_RIGHTS.md",
    "docs/maintenance.md",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/ISSUE_TEMPLATE/case-submission.yml",
    ".github/ISSUE_TEMPLATE/correction.yml",
    ".github/workflows/validate.yml",
    ".github/workflows/pages.yml",
    ".nojekyll",
)


def check_generated(path: Path, expected: str, errors: list[str]) -> str:
    if not path.is_file():
        errors.append(f"Missing {path.relative_to(ROOT)}")
        return ""
    actual = path.read_text(encoding="utf-8")
    if actual != expected:
        errors.append(f"{path.relative_to(ROOT)} has stale generated content")
    return actual


def check_case_data(current: list[dict], historical: list[dict], errors: list[str]) -> None:
    category_membership = Counter(
        (category["id"], number)
        for category in DATA["categories"]
        for number in category["case_numbers"]
    )
    if category_membership != Counter((case["category"], case["number"]) for case in historical):
        errors.append("Every historical case must appear exactly once in its recorded category")

    for label, cases in [("1.0", historical), ("1.5", current)]:
        numbers = [case["number"] for case in cases]
        if numbers != list(range(1, len(cases) + 1)) or not cases:
            errors.append(f"Seed Audio {label} must have contiguous case numbers")
        if len({case["source_url"] for case in cases}) != len(cases):
            errors.append(f"Seed Audio {label} has duplicate case source URLs")
        for case in cases:
            number = case["number"]
            for field in ("title", "takeaway", "notes", "author"):
                if not case[field].strip():
                    errors.append(f"Seed Audio {label} case {number} has empty {field}")
            for url in [case["source_url"], case["author_url"], *(item["url"] for item in case.get("source_media", []))]:
                if urlsplit(url).scheme != "https" or not urlsplit(url).netloc:
                    errors.append(f"Seed Audio {label} case {number} has an invalid public URL")
            date.fromisoformat(case["date"])

    if len(historical) != 21:
        errors.append("The 1.0 archive must retain all 21 original cases")


def main() -> int:
    errors: list[str] = []
    historical = DATA["cases"]
    current = load_data("use-cases-1.5.json")["cases"]
    localized = load_data("seed-audio-1.5-locales.json")
    config = load_data("usecase-update-config.json")
    check_case_data(current, historical, errors)
    for name in COMMUNITY_FILES:
        if not (ROOT / name).is_file():
            errors.append(f"Missing {name}")
    indexed = next((row for row in load_data("source-index.json") if row["id"] == "seed-audio-1-5-guide-sources"), {})
    if indexed.get("source_urls") != [case["source_url"] for case in current]:
        errors.append("The public 1.5 source index differs from the case data")
    if set(localized) != set(LOCALES):
        errors.append("The 1.5 translation file must cover all 11 locales")
    banner = config["banner_policy"]["source"]
    if not (ROOT / banner).is_file():
        errors.append(f"Missing banner {banner}")

    for locale, entry in LOCALES.items():
        filename = entry["file"]
        copy = localized[locale]
        if locale != "en" and set(copy["cases"]) != {str(case["number"]) for case in current}:
            errors.append(f"{filename} copy does not cover the complete 1.5 case set")
        root = check_generated(ROOT / filename, render_homepage(locale, LOCALES, badge, current, copy), errors)
        archive = check_generated(
            ROOT / HISTORY / filename,
            render_archive(build_readme(locale), filename, copy["headings"]["quick"]),
            errors,
        )
        headings = re.findall(r"^## (.+)$", root, re.MULTILINE)
        if not headings or headings[0] != f"⚡ {copy['headings']['quick']}":
            errors.append(f"{filename} must start with the Seed Audio 1.5 usage steps")
        if f'src="{banner}"' not in root:
            errors.append(f"{filename} does not use the configured cover")
        if "star-history.com" in root or "star-history.com" in archive:
            errors.append(f"{filename} or its archived edition displays Star History")
        if re.search(r"bytedance\.larkoffice\.com|x-tos-signature|private-cases/", root + archive, re.IGNORECASE):
            errors.append(f"{filename} references a restricted document or temporary media")
        for case in current:
            number = case["number"]
            anchor = f"{CASE_ANCHOR}-{number}"
            if root.count(f'<a id="{anchor}"></a>') != 1 or root.count(f"](#{anchor})") != 1:
                errors.append(f"{filename} is missing a unique 1.5 case {number} and Menu link")
        for case in historical:
            number = case["number"]
            alias = f'<a id="case-{number}"></a>[{number}]({HISTORY}/{filename}#case-{number})'
            if alias not in root or archive.count(f'<a id="case-{number}"></a>') != 1:
                errors.append(f"{filename} or its archived edition is missing historical case {number}")
            if archive.count(f"](#case-{number})") != 1:
                errors.append(f"{filename} archive Menu omits or duplicates case {number}")

    for case in historical:
        media = case["media"]
        path = ROOT / (media.get("thumbnail_path") or media["path"])
        if not path.is_file():
            errors.append(f"Missing legacy thumbnail {path.relative_to(ROOT)}")
        if media["type"] == "video":
            path = ROOT / "docs" / "player" / f"case-{case['number']:02d}.html"
            check_generated(path, build_player_page(case), errors)

    if errors:
        print("FAIL")
        print("\n".join(errors))
        return 1
    print(f"PASS: {len(LOCALES)} homepages, {len(current)} current cases, {len(historical)} archived cases")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
