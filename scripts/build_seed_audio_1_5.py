"""Render the current guide and the index of its archived cases."""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import urlencode, urlsplit, urlunsplit


ROOT = Path(__file__).resolve().parents[1]
EVOLINK_LANDING = "https://evolink.ai/seed-audio-1-5"
EVOLINK_DOCS = "https://evolink.ai/docs/en/api-manual/audio-series/seed-audio-1.5"
EVOLINK_MCP = "https://evolink.ai/mcp"
EVOLINK_PLAYGROUND = EVOLINK_LANDING + "#playground"
EVOLINK_KEYS = "https://evolink.ai/dashboard/keys"
EVOLINK_API = "https://api.evolink.ai"
REPOSITORY_SLUG = "Awesome-Seed-Audio-1.5-Guide-and-Usecases"
REPOSITORY_URL = f"https://github.com/Evolink-AI/{REPOSITORY_SLUG}"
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
    target = urlsplit(url)
    query = "&".join(filter(None, (target.query, params)))
    return urlunsplit(target._replace(query=query))


def catalog_rows(current: list[dict], history: list[dict]) -> list[dict]:
    offset = max(case["number"] for case in history)
    return [
        {**case, "number": offset + case["number"], "alias": case["number"], "model_version": "1.5"}
        for case in current
    ] + [
        {**case, "category": "seed-audio-1-0", "model_version": "1.0"}
        for case in history
    ]


def render_curated_index(cases: list[dict]) -> str:
    lines = [
        "# Seed Audio use cases",
        "",
        f"{sum(case['model_version'] == '1.5' for case in cases)} Seed Audio 1.5 cases and "
        f"{sum(case['model_version'] == '1.0' for case in cases)} Seed Audio 1.0 cases.",
        "",
        "| Case | Version | Takeaway | Type | Date | Source |",
        "|---|---|---|---|---|---|",
    ]
    for case in cases:
        page = "../README.md" if case["model_version"] == "1.5" else "../docs/seed-audio-1.0/README.md"
        takeaway = case["takeaway"].replace("|", "&#124;").replace("\n", " ")
        title = case["title"].replace("|", "&#124;")
        lines.append(
            f"| [{title}]({page}#case-{case['number']}) | {case['model_version']} | "
            f"{takeaway} | {case['type']} | {case['date']} | "
            f"[@{case['author']}]({case['source_url']}) |"
        )
    return "\n".join(lines) + "\n"


def api_quick_start(copy: dict) -> list[str]:
    body = json.dumps({
        "model": WORKFLOWS["separation"],
        "audio_urls": ["https://example.com/your-audio.wav"],
        "prompt": "Separate the spoken voice, music, and other sounds. Keep all tracks time-aligned.",
        "format": "wav",
        "sample_rate": 44100,
    }, indent=2)
    continuation = " " + chr(92)
    headers = '-H "Authorization: Bearer $EVOLINK_API_KEY"'
    return [
        copy["api_input"],
        "",
        "```bash",
        f"curl --fail-with-body --request POST {EVOLINK_API}/v1/audios/generations" + continuation,
        f"  {headers}" + continuation,
        '  -H "Content-Type: application/json"' + continuation,
        f"  -d '{body}'",
        "```",
        "",
        f"`POST {EVOLINK_API}/v1/audios/generations`",
        "",
        copy["api_result"],
        "",
        "```bash",
        "TASK_ID='paste-task-id-here'",
        f'curl --fail-with-body "{EVOLINK_API}/v1/tasks/$TASK_ID"' + continuation,
        f"  {headers}",
        "```",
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
    section_shortcuts = (
        ("introduction", "intro"),
        ("overview", "overview"),
        ("how-to-write-prompts", "prompts"),
        ("scene-audio", "workflows"),
        ("seed-audio-1-0", "history_section"),
    )
    current_count = sum(case["model_version"] == "1.5" for case in cases)
    lines = [
        '<div align="center">',
        "",
        f'<a href="{tracked_url(EVOLINK_LANDING, "banner", "readme_banner").replace("&", "&amp;")}"><img src="{banner}" alt="Seed Audio 1.5" width="760"></a>',
        "",
        "[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)",
        "",
        badge(headings["try"], "3e64ff", tracked_url(EVOLINK_PLAYGROUND, "badge", "model_try")),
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
        f"> [{headings['quick']}](#quick-start) · [{headings['get_key']}]({tracked_url(EVOLINK_KEYS, 'readme', 'first_use_key')})",
        "",
        '<a id="introduction"></a>',
        f"## 🍌 {headings['intro']}",
        "",
        copy["intro"],
        "",
        '<a id="overview"></a>',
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
        f"[{headings['try']}]({tracked_url(EVOLINK_PLAYGROUND, 'quickstart', 'quickstart_playground')}) · [{headings['get_key']}]({tracked_url(EVOLINK_KEYS, 'quickstart', 'api_key')})",
        "",
        f"**{headings['sample']}:**",
        "",
        "```",
        STARTER_PROMPT,
        "```",
        "",
        *api_quick_start(copy),
        "",
        f"[{headings['docs']}]({tracked_url(EVOLINK_DOCS + '/' + WORKFLOWS['scene'], 'quickstart', 'quickstart_docs')}) · "
        f"[{headings['mcp']}]({tracked_url(EVOLINK_MCP, 'quickstart', 'quickstart_mcp')}) · "
        f"[{headings['tutorial']}]({tracked_url(EVOLINK_PROMPT_GUIDE, 'quickstart', 'first_task_guide')})",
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
        " · ".join(f"[{headings[label]}](#{target})" for target, label in section_shortcuts),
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
                if case.get("prompt"):
                    lines.extend([f"**{headings['source_prompt']}:**", "", "```", case["prompt"], "```", ""])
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
        f"*{copy['corrections']} [GitHub Issues]({REPOSITORY_URL}/issues/new/choose).*",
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
