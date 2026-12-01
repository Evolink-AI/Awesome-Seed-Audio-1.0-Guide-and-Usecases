#!/usr/bin/env python3
"""Check generated editions, historical identities and source links."""

from __future__ import annotations

from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
import os
import re
import struct
import sys

sys.dont_write_bytecode = True
from build_readmes import DATA, LOCALES, PAGES_PLAYER_BASE, ROOT, badge, build_player_page, build_readme, homepage_cases
from build_seed_audio_1_5 import (
    CASE_ANCHOR,
    CURRENT_ALIAS,
    EVOLINK_API,
    EVOLINK_KEYS,
    EVOLINK_PLAYGROUND,
    HISTORY,
    REPOSITORY_URL,
    catalog_rows,
    load_data,
    render_archive,
    render_curated_index,
    render_homepage,
    tracked_url,
)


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
    for case in historical:
        for key in ("remote_url", "poster_url") if case["media"]["type"] == "video" else ("remote_url",):
            if ".r2.dev/github-repo-media/" not in case["media"].get(key, ""):
                errors.append(f"Seed Audio 1.0 case {case['number']} has an unconfigured {key}")
    for case in current:
        for asset in case["source_media"]:
            fields = ("image_url",) if asset["type"] == "image" else ("poster_url", "playback_url")
            if "source_sha256" in asset and not re.fullmatch(r"[0-9a-f]{64}", asset["source_sha256"]):
                errors.append(f"Seed Audio 1.5 case {case['number']} has an invalid source media checksum")
            if "source_poster_url" in asset and urlsplit(asset["source_poster_url"]).scheme != "https":
                errors.append(f"Seed Audio 1.5 case {case['number']} has an invalid publisher poster URL")
            if any(".r2.dev/github-repo-media/" not in asset.get(key, "") for key in fields):
                errors.append(f"Seed Audio 1.5 case {case['number']} has an unconfigured media asset")


def check_navigation(filename: str, homepage: str, archive: str, historical: list[dict], errors: list[str]) -> None:
    anchors = set(re.findall(r'^<a id="([^"]+)"></a>', homepage, re.MULTILINE))
    links = set(re.findall(r'\]\(#([^()]+)\)', homepage))
    shortcut_targets = {"introduction", "overview", "quick-start", "how-to-write-prompts", "scene-audio", "seed-audio-1-0"}
    if links - anchors or not shortcut_targets <= links:
        errors.append(f"{filename} contains missing or unresolved guide or case links")

    header = homepage.split("</div>", 1)[0]
    playground = tracked_url(EVOLINK_PLAYGROUND, "badge", "model_try")
    if not (0 <= header.find("](LICENSE)") < header.find(playground) < header.find("](README_es.md)")):
        errors.append(f"{filename} must show the Playground badge between License and language badges")

    quick_start = homepage.partition('<a id="quick-start"></a>')[2].partition('<a id="how-to-write-prompts"></a>')[0]
    required = (
        tracked_url(EVOLINK_PLAYGROUND, "quickstart", "quickstart_playground"),
        tracked_url(EVOLINK_KEYS, "quickstart", "api_key"),
        f"--request POST {EVOLINK_API}/v1/audios/generations",
        f"{EVOLINK_API}/v1/tasks/$TASK_ID",
    )
    if not all(target in quick_start for target in required):
        errors.append(f"{filename} is missing the Playground, key or API task flow")

    expected_players = Counter(
        f"{PAGES_PLAYER_BASE}/case-{case['number']:02d}.html"
        for case in historical if case["media"]["type"] == "video"
    )
    actual_players = Counter(re.findall(r'https://[^/\s]+\.github\.io/[^\s)]+/docs/player/case-\d+\.html', archive))
    if actual_players != expected_players:
        errors.append(f"{filename} archive player links must use the current Pages site exactly once per video")


def main() -> int:
    errors: list[str] = []
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    if repository.lower().startswith("evolink-ai/") and repository.lower() != REPOSITORY_URL.removeprefix("https://github.com/").lower():
        errors.append("GitHub's repository name differs from the generated GitHub and Pages routes")
    historical = DATA["cases"]
    current = load_data("use-cases-1.5.json")["cases"]
    localized = load_data("seed-audio-1.5-locales.json")
    config = load_data("usecase-update-config.json")
    catalog = catalog_rows(current, historical)
    check_case_data(current, historical, errors)
    check_generated(ROOT / "data/usecase-catalog.md", render_curated_index(catalog), errors)
    indexed_cases = load_data(config["structured_data"]["path"].removeprefix("data/"))["cases"]
    index_fields = ("number", "title", "takeaway", "category", "source_url", "author", "author_url", "type", "date", "model_version")
    if indexed_cases != [{field: case[field] for field in index_fields} for case in catalog]:
        errors.append("The generated cross-version catalog differs from its source case data")
    for name in COMMUNITY_FILES:
        if not (ROOT / name).is_file():
            errors.append(f"Missing {name}")
    indexed = next((row for row in load_data("source-index.json") if row["id"] == "seed-audio-1-5-guide-sources"), {})
    if indexed.get("source_urls") != [case["source_url"] for case in current]:
        errors.append("The public 1.5 source index differs from the case data")
    if set(localized) != set(LOCALES):
        errors.append("The 1.5 translation file must cover all 11 locales")
    banner = config["banner_policy"]["source"]
    if config["banner_policy"]["mode"] != "shared-r2" or not banner.startswith("https://") or ".r2.dev/github-repo-media/" not in banner:
        errors.append("The 1.5 cover must have a configured shared R2 URL")
    try:
        with (ROOT / "images/seed-audio-1-5.png").open("rb") as cover:
            header = cover.read(24)
        if len(header) != 24 or header[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR":
            raise ValueError("invalid PNG header")
        width, height = struct.unpack(">II", header[16:])
        if height == 0 or 2 * width != 5 * height:
            errors.append(f"The 1.5 cover must have a 5:2 aspect ratio, found {width}x{height}")
    except (OSError, ValueError):
        errors.append("The 1.5 cover must be a readable PNG")

    for locale, entry in LOCALES.items():
        filename = entry["file"]
        copy = localized[locale]
        if locale != "en" and set(copy["cases"]) != {str(case["number"]) for case in current}:
            errors.append(f"{filename} copy does not cover the complete 1.5 case set")
        root = check_generated(ROOT / filename, render_homepage(locale, LOCALES, badge, homepage_cases(locale, catalog, copy), copy, banner), errors)
        archive = check_generated(
            ROOT / HISTORY / filename,
            render_archive(build_readme(locale), filename, copy["headings"]["quick"]),
            errors,
        )
        check_navigation(filename, root, archive, historical, errors)
        headings = re.findall(r"^## (.+)$", root, re.MULTILINE)
        section_order = (("🍌", "intro"), ("📊", "overview"), ("⚡", "quick"), ("✍️", "prompts"), ("📑", "menu"))
        expected = [f"{icon} {copy['headings'][key]}" for icon, key in section_order]
        if headings[:len(expected)] != expected or f"> **{copy['headings']['start_here']}**" not in root.split("## ", 1)[0]:
            errors.append(f"{filename} must lead with usage steps and preserve the standard section order")
        if f'src="{banner}"' not in root:
            errors.append(f"{filename} does not use the configured cover")
        if "star-history.com" in root or "star-history.com" in archive:
            errors.append(f"{filename} or its archived edition displays Star History")
        if re.search(r"bytedance\.larkoffice\.com|x-tos-signature|private-cases/", root + archive, re.IGNORECASE):
            errors.append(f"{filename} references a restricted document or temporary media")
        for case in catalog:
            number = case["number"]
            anchor = f"{CASE_ANCHOR}-{number}"
            if root.count(f'<a id="{anchor}"></a>') != 1 or root.count(f"](#{anchor})") != 1:
                errors.append(f"{filename} is missing a unique case {number} and Menu link")
            if "alias" in case and root.count(f'<a id="{CURRENT_ALIAS}-{case["alias"]}"></a>') != 1:
                errors.append(f"{filename} lost the previous 1.5 fragment for case {number}")
        for case in historical:
            number = case["number"]
            if f"]({HISTORY}/{filename}#case-{number})" not in root or archive.count(f'<a id="case-{number}"></a>') != 1:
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
