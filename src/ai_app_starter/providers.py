from __future__ import annotations

from dataclasses import dataclass


@dataclass
class LLMResponse:
    summary: str
    actions: list[str]
    risks: list[str]


class MockLLMProvider:
    """
    A deterministic provider for classroom demos.
    It extracts simple patterns instead of calling an external model.
    """

    def summarize(self, text: str) -> LLMResponse:
        lines = [line.strip("- ").strip() for line in text.splitlines() if line.strip()]
        summary = f"{len(lines)} operational notes were processed into a single action brief."

        actions = []
        risks = []
        for line in lines:
            lowered = line.lower()
            if any(keyword in lowered for keyword in ("need", "follow up", "confirm", "schedule", "prepare")):
                actions.append(line)
            if any(keyword in lowered for keyword in ("risk", "delay", "blocked", "incident", "issue")):
                risks.append(line)

        if not actions:
            actions.append("Review the notes and assign at least one owner for the next update.")
        if not risks:
            risks.append("No critical risk keyword detected. Human review is still required.")

        return LLMResponse(summary=summary, actions=actions[:5], risks=risks[:5])
