# Contributing

Thanks for contributing to this AI application teaching repository.

## Good Contributions

- new workflow examples with clear business value
- better output formatting or prompt scaffolding
- adapters for real model providers that keep the offline path intact
- documentation that helps learners understand the workflow design

## Contribution Rules

- keep the offline mock path runnable
- favor small, understandable workflows over framework-heavy abstractions
- treat AI output as draft material that should still allow human review
- update `CHANGELOG.md` for visible repository changes

## Local Checks

```bash
python app.py ops-brief --input examples/weekly_ops_notes.txt --output output/ops_brief.md
python app.py faq-draft --input examples/course_faq_notes.txt --output output/course_faq.md
```
