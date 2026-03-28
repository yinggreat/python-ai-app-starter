from __future__ import annotations

from pathlib import Path

from providers import LLMResponse


def load_notes(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def render_markdown(response: LLMResponse, raw_text: str) -> str:
    lines = [
        "# Weekly AI Operations Brief",
        "",
        "## Summary",
        response.summary,
        "",
        "## Follow-Up Actions",
    ]

    for action in response.actions:
        lines.append(f"- {action}")

    lines.append("")
    lines.append("## Risks")
    for risk in response.risks:
        lines.append(f"- {risk}")

    lines.extend(
        [
            "",
            "## Source Notes",
            "```text",
            raw_text.strip(),
            "```",
            "",
            "_Generated with the offline mock provider. Replace it with a live provider when needed._",
        ]
    )

    return "\n".join(lines) + "\n"
