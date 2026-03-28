from __future__ import annotations

import argparse
from pathlib import Path
import sys


REPO_ROOT = Path(__file__).resolve().parent
SRC_ROOT = REPO_ROOT / "src" / "ai_app_starter"
sys.path.insert(0, str(SRC_ROOT))

from providers import MockLLMProvider
from faq_tools import load_faq_notes, parse_faq_notes, render_faq_markdown
from workflows import load_notes, render_markdown


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run AI workflow demos.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    brief_parser = subparsers.add_parser("ops-brief", help="Generate an operations brief")
    brief_parser.add_argument("--input", required=True, help="Path to the raw notes text file")
    brief_parser.add_argument("--output", default="output/ops_brief.md", help="Path to the Markdown output file")

    faq_parser = subparsers.add_parser("faq-draft", help="Generate a course FAQ draft")
    faq_parser.add_argument("--input", required=True, help="Path to the FAQ notes text file")
    faq_parser.add_argument("--output", default="output/course_faq.md", help="Path to the Markdown output file")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    input_path = Path(args.input)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if args.command == "ops-brief":
        notes = load_notes(input_path)
        provider = MockLLMProvider()
        response = provider.summarize(notes)
        output_path.write_text(render_markdown(response, notes), encoding="utf-8")
        print(f"AI brief written to {output_path.resolve()}")
        return

    faq_notes = load_faq_notes(input_path)
    items = parse_faq_notes(faq_notes)
    output_path.write_text(render_faq_markdown(items), encoding="utf-8")
    print(f"FAQ draft written to {output_path.resolve()}")


if __name__ == "__main__":
    main()
