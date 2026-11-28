"""Render the current guide and its versioned navigation."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BYTEPLUS_GUIDE = "https://byteplus-sa.github.io/ComfyUI-BytePlus-ModelArk/nodes/seed-audio-1-5/"
HISTORY = "docs/seed-audio-1.0"
CASE_ANCHOR = "seed-audio-1-5-case"


def load_data(name: str) -> dict:
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def render_homepage(locale: str, locales: dict, badge, cases: list[dict], copy: dict) -> str:
    headings = copy["headings"]
    usage = copy["steps"]
    case_copy = (
        {str(case["number"]): (case["title"], case["takeaway"], case["notes"]) for case in cases}
        if locale == "en" else copy["cases"]
    )
    edition = locales[locale]["file"]
    navigation = " ".join(badge(item["label"], item["color"], item["file"]) for item in locales.values())
    lines = [
        '<div align="center">',
        "",
        f'<a href="{BYTEPLUS_GUIDE}"><img src="images/seed-audio-1-5.png" alt="Seed Audio 1.5" width="760"></a>',
        "",
        "[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)",
        "",
        navigation,
        "",
        "</div>",
        "",
        f"# Seed Audio 1.5 · {headings['title']}",
        "",
        '<a id="quick-start"></a>',
        f"## ⚡ {headings['quick']}",
        "",
        *(f"{number}. {step}" for number, step in enumerate(usage, 1)),
        "",
        f"{headings['sample']}",
        "",
        '> A warm English voice says: "Welcome to creative sound."',
        "",
        f"[{headings['docs']}]({BYTEPLUS_GUIDE}) · [{headings['history']}]({HISTORY}/{edition})",
        "",
        f"## 🍌 {headings['intro']}",
        "",
        copy["intro"],
        "",
        f"## 📊 {headings['overview']}",
        "",
        f"- **{len(cases)} {headings['count']}**. {copy['overview']}",
        f"- {copy['fields']}",
        "",
        "> [!NOTE]",
        f"> {copy['note']}",
        "",
        f"## 📑 {headings['menu']}",
        "",
        f"| {headings['case']} | {headings['goal']} |",
        "|---|---|",
    ]
    for case in cases:
        number = case["number"]
        title, takeaway, _ = case_copy[str(number)]
        lines.append(f"| [{headings['case']} {number}: {title}](#{CASE_ANCHOR}-{number}) | {takeaway} |")
    lines.extend(["", '<a id="scene-audio"></a>', f"## {headings['workflows']}", ""])
    for case in cases:
        number = case["number"]
        title, takeaway, notes = case_copy[str(number)]
        lines.extend([
            f'<a id="{CASE_ANCHOR}-{number}"></a>',
            f"### {headings['case']} {number}: [{title}]({case['source_url']}) ({headings['by']} [@{case['author']}]({case['author_url']}))",
            "",
            f"**{takeaway}**",
            "",
            notes,
            "",
        ])
        if case["source_media"]:
            lines.extend([
                " · ".join(f"[{headings[item['label']]}]({item['url']})" for item in case["source_media"]),
                "",
            ])
        lines.append(f"Type: {case['type']} | Date: {case['date']}")
        if case["date_basis"] == "observed":
            lines.extend(["", f"*{headings['observed']}*"])
        lines.extend(["", "---", ""])

    lines.extend([
        f"## {headings['history_section']}",
        "",
        f"[{headings['history']}]({HISTORY}/{edition})",
        "",
    ])
    for start in (1, 8, 15):
        aliases = [
            f'<a id="case-{number}"></a>[{number}]({HISTORY}/{edition}#case-{number})'
            for number in range(start, start + 7)
        ]
        lines.extend([" · ".join(aliases), ""])
    lines.extend([
        f"## {headings['related']}",
        "",
        "[ComfyUI BytePlus ModelArk](https://github.com/byteplus-sa/ComfyUI-BytePlus-ModelArk)",
        "",
        '<a id="acknowledge"></a>',
        f"## 🙏 {headings['ack']}",
        "",
        ", ".join(f"[@{case['author']}]({case['author_url']})" for case in cases),
        "",
        f"{copy['corrections']} [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.0-Guide-and-Usecases/issues/new/choose).",
        "",
    ])
    return "\n".join(lines)


def render_archive(content: str, edition: str, home_label: str) -> str:
    path_pattern = r"\]\((?P<path>(?:LICENSE|docs/[^)]+|data/[^)]+|media/[^)]+|images/[^)]+))\)"
    content = re.sub(path_pattern, lambda item: f"](../../{item['path']})", content)
    content = content.replace('src="images/', 'src="../../images/')
    content = re.sub(
        r"(\n# [^\n]+\n)",
        lambda item: f"{item[1]}\n[{home_label}](../../{edition})\n",
        content,
        count=1,
    )
    return content
