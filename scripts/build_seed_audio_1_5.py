"""Render the current guide and the index of its archived cases."""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import urlencode


ROOT = Path(__file__).resolve().parents[1]
EVOLINK_LANDING = "https://evolink.ai/seed-audio-1-5"
EVOLINK_DOCS = "https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5"
EVOLINK_MCP = "https://evolink.ai/mcp"
EVOLINK_PROMPT_GUIDE = "https://evolink.ai/blog/how-to-use-seed-audio-1-5"
EVOLINK_SEPARATION_GUIDE = "https://evolink.ai/blog/seed-audio-1-5-audio-separation-prompts"
CAMPAIGN = "awesome-seed-audio-1-5-usecases"
HISTORY = "docs/seed-audio-1.0"
CASE_ANCHOR = "case"
CURRENT_ALIAS = "seed-audio-1-5-case"
WORKFLOWS = {
    "scene": "seed-audio-1.5",
    "video_to_audio": "seed-audio-1.5-video-to-audio",
    "video_dubbing": "seed-audio-1.5-video-dubbing",
    "separation": "seed-audio-1.5-audio-separation",
}
STARTER_PROMPT = 'A warm English-speaking narrator says: "The rain has finally stopped." Read only that line, slowly and clearly, with no music.'
PROMPT_EXAMPLES = (
    'A calm English-speaking host says: "The studio is ready." Speak at a relaxed pace over quiet room tone. No music.',
    'Setting: a quiet recording studio.\nHost, low and steady: "The studio is ready."\nGuest, brighter and slightly quicker: "Let’s do one more take."\nA chair scrapes between the lines. Keep the dialogue clear over the room tone.',
    '[0.0:5.0] Quiet indoor room tone.\n[0.3:0.7] A short latch click near the listener.\n[1.0:2.8] A calm host says in English: "The studio is ready."\n[2.0:5.0] Soft piano enters below the voice and fades out at the end. Read only the quoted dialogue.',
)


def load_data(name: str):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def tracked_url(url: str, medium: str, content: str) -> str:
    params = urlencode({
        "utm_source": "github",
        "utm_medium": medium,
        "utm_campaign": CAMPAIGN,
        "utm_content": content,
    })
    return f"{url}?{params}"


def catalog_rows(current: list[dict], history: list[dict]) -> list[dict]:
    offset = max(case["number"] for case in history)
    return [
        {**case, "number": offset + case["number"], "alias": case["number"], "model_version": "1.5"}
        for case in current
    ] + [
        {**case, "category": "seed-audio-1-0", "model_version": "1.0"}
        for case in history
    ]


def render_homepage(locale: str, locales: dict, badge, cases: list[dict], copy: dict, banner: str) -> str:
    headings = copy["headings"]
    edition = locales[locale]["file"]
    navigation = " ".join(badge(item["label"], item["color"], item["file"]) for item in locales.values())
    categories = {"scene-audio": ("🔊", headings["workflows"]), "seed-audio-1-0": ("🗂", headings["history_section"])}
    section_links = [
        ("quick-start", headings["quick"], copy["navigation_purposes"]["quick"]),
        ("related-repositories", headings["related"], copy["navigation_purposes"]["related"]),
        ("acknowledge", headings["ack"], copy["navigation_purposes"]["ack"]),
    ]
    current_count = sum(case["model_version"] == "1.5" for case in cases)
    lines = [
        '<div align="center">',
        "",
        f'<a href="{tracked_url(EVOLINK_LANDING, "banner", "readme_banner").replace("&", "&amp;")}"><img src="{banner}" alt="Seed Audio 1.5" width="760"></a>',
        "",
        "[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)",
        "",
        navigation,
        "",
        "</div>",
        "",
        f"# Seed Audio 1.5 · {headings['title']}",
        "",
        f"> **{headings['start_here']}**",
        ">",
        *(f"> {number}. {step}" for number, step in enumerate(copy["steps"], 1)),
        ">",
        f"> [{headings['docs']}]({tracked_url(EVOLINK_DOCS + '/' + WORKFLOWS['scene'], 'readme', 'first_use_docs')}) · [{headings['mcp']}]({tracked_url(EVOLINK_MCP, 'readme', 'first_use_mcp')})",
        "",
        f"## 🍌 {headings['intro']}",
        "",
        copy["intro"],
        "",
        f"## 📊 {headings['overview']}",
        "",
        copy["overview"],
        "",
        f"| {headings['workflow']} | {headings['material']} | {headings['result']} |",
        "|---|---|---|",
        *(
            f"| [{mode}]({tracked_url(EVOLINK_DOCS + '/' + slug, 'readme', 'overview_' + key)}) | {material} | {result} |"
            for (key, slug), (mode, material, result) in zip(WORKFLOWS.items(), copy["workflows"])
        ),
        "",
        f"**{current_count} {headings['count']}.** {copy['fields']}",
        "",
        "> [!NOTE]",
        f"> {copy['note']}",
        "",
        f"[{headings['prompts']}](#how-to-write-prompts) · [{headings['landing']}]({tracked_url(EVOLINK_LANDING, 'readme', 'landing_overview')})",
        "",
        '<a id="quick-start"></a>',
        f"## ⚡ {headings['quick']}",
        "",
        copy["quick_start"],
        "",
        f"[{headings['tutorial']}]({tracked_url(EVOLINK_PROMPT_GUIDE, 'quickstart', 'first_task_guide')}) · [{headings['history']}]({HISTORY}/{edition})",
        "",
        f"**{headings['sample']}:**",
        "",
        "```",
        STARTER_PROMPT,
        "```",
        "",
        '<a id="how-to-write-prompts"></a>',
        f"## ✍️ {headings['prompts']}",
        "",
        copy["prompt_intro"],
        "",
    ]
    for level, example in zip(copy["prompt_levels"], PROMPT_EXAMPLES):
        lines.extend([f"**{level[0]}**", "", level[1], "", "```", example, "```", ""])
    lines.extend([
        f"**{headings['prompt_tips']}**",
        "",
        *(f"- {tip}" for tip in copy["prompt_tips"]),
        "",
        f"[{headings['separation_guide']}]({tracked_url(EVOLINK_SEPARATION_GUIDE, 'readme', 'prompt_separation_guide')})",
        "",
        f"## 📑 {headings['menu']}",
        "",
        f"| {headings['case']} | {headings['category']} | {headings['goal']} | {headings['type']} |",
        "|---|---|---|---|",
    ])
    for case in cases:
        category = categories[case["category"]][1]
        lines.append(f"| [{case['title']}](#{CASE_ANCHOR}-{case['number']}) | {category} | {case['takeaway']} | {case['type']} |")
    lines.extend(["", f"| {headings['section']} | {headings['purpose']} |", "|---|---|"])
    for target, label, purpose in section_links:
        lines.append(f"| [{label}](#{target}) | {purpose} |")

    for category_id, (icon, label) in categories.items():
        lines.extend(["", f"## {icon} {label}", f'<a id="{category_id}"></a>', ""])
        if category_id == "seed-audio-1-0":
            lines.extend([f"[{headings['history']}]({HISTORY}/{edition})", ""])
        for case in cases:
            if case["category"] != category_id:
                continue
            number = case["number"]
            if "alias" in case:
                lines.append(f'<a id="{CURRENT_ALIAS}-{case["alias"]}"></a>')
            lines.extend([
                f'<a id="{CASE_ANCHOR}-{number}"></a>',
                f"### {headings['case']} {number}: [{case['title']}]({case['source_url']}) ({headings['by']} [@{case['author']}]({case['author_url']}))",
                "",
                f"**{case['takeaway']}**",
                "",
            ])
            if case["model_version"] == "1.5":
                lines.extend([case["notes"], ""])
                for item in case["source_media"]:
                    label = headings[item["label"]]
                    media = f"![{label}]({item['image_url']})" if item["type"] == "image" else f"[![{label}]({item['poster_url']})]({item['playback_url']})"
                    lines.extend([media, ""])
                if case["date_basis"] == "observed":
                    lines.extend([f"*{headings['observed']}*", ""])
            else:
                lines.extend([f"[{headings['archive_case']}]({HISTORY}/{edition}#case-{number})", ""])
            lines.extend([
                f"{headings['type']}: {case['type']} | {headings['date']}: {case['date']}",
                "",
                "---",
                "",
            ])

    credits = {}
    for case in sorted(cases, key=lambda item: item["number"]):
        credits.setdefault(case["author_url"], case["author"])
    lines.extend([
        '<a id="related-repositories"></a>',
        f"## {headings['related']}",
        "",
        "[EvoLink MCP Plugin](https://github.com/Evolink-AI/mcp-plugin)",
        "",
        '<a id="acknowledge"></a>',
        f"## 🙏 {headings['ack']}",
        "",
        ", ".join(f"[@{author}]({url})" for url, author in credits.items()),
        "",
        f"*{copy['corrections']} [GitHub Issues](https://github.com/Evolink-AI/Awesome-Seed-Audio-1.0-Guide-and-Usecases/issues/new/choose).*",
        "",
    ])
    return "\n".join(lines)


def render_archive(content: str, edition: str, home_label: str) -> str:
    path_pattern = r"\]\((?P<path>(?:LICENSE|docs/[^)]+|data/[^)]+|media/[^)]+|images/[^)]+))\)"
    content = re.sub(path_pattern, lambda item: f"](../../{item['path']})", content)
    return re.sub(
        r"(\n# [^\n]+\n)",
        lambda item: f"{item[1]}\n[{home_label}](../../{edition})\n",
        content,
        count=1,
    )
