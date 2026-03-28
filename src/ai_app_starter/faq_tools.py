from __future__ import annotations

from pathlib import Path


def load_faq_notes(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def parse_faq_notes(text: str) -> list[dict]:
    items: list[dict] = []
    current: dict[str, str] = {}

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            if current:
                items.append(current)
                current = {}
            continue

        if line.startswith("Q:"):
            current["question"] = line[2:].strip()
        elif line.startswith("A:"):
            current["answer"] = line[2:].strip()
        elif line.startswith("Tag:"):
            current["tag"] = line[4:].strip()

    if current:
        items.append(current)

    return [item for item in items if "question" in item and "answer" in item]


def render_faq_markdown(items: list[dict]) -> str:
    lines = [
        "# Course FAQ Draft",
        "",
        "> This draft is generated from structured notes and can be handed to a live model or edited by a human instructor.",
        "",
    ]

    for item in items:
        lines.append(f"## {item['question']}")
        lines.append(f"- Suggested answer: {item['answer']}")
        lines.append(f"- Tag: {item.get('tag', 'general')}")
        lines.append("")

    lines.extend(
        [
            "## 使用建议",
            "- 先让助教或讲师人工过一遍，再发布到课程主页或社群文档。",
            "- 后续替换成真实模型时，可在这里增加重写、润色和风格统一步骤。",
            "",
        ]
    )
    return "\n".join(lines)
