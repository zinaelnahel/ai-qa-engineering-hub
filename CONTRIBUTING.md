# Contributing

Thanks for helping make AI QA easier to learn! Every correction makes the hub more trustworthy.

## Quick ways to help

| You found… | Do this |
|---|---|
| A factual error, unclear explanation or wrong quiz answer | [Report a content problem](https://github.com/zinaelnahel/ai-qa-engineering-hub/issues/new?template=content-error.yml), or use the **⚑ Report a problem** badge on any lesson |
| A great article, paper or tool | [Suggest a resource](https://github.com/zinaelnahel/ai-qa-engineering-hub/issues/new?template=suggest-resource.yml) |
| A feed that should be in the daily news | Open a PR adding it to `data/sources.json` |
| A bug in a widget or game | [Open an issue](https://github.com/zinaelnahel/ai-qa-engineering-hub/issues/new) with your browser and steps |

## Content principles

- **Plain language first.** Explain it so a tester new to AI understands it, then go deeper.
- **Show, don't just tell.** Prefer a diagram, example trace or widget over another paragraph.
- **Be precise about uncertainty.** Say when something is a simplification, and link the source.
- **Original words only.** Summarise and link; don't copy text from articles or papers.
- **Vendor-neutral.** Describe what tools are for, not which one to buy.

## Editing locally

```bash
pip install -r requirements-dev.txt
mkdocs serve          # live preview at http://127.0.0.1:8000
pytest -q             # tests for the news updater and link checker
mkdocs build --strict # must pass: CI rejects broken internal links
```

Each lesson has front matter (`module`, `number`, `minutes`, `level`, `reviewed`).
When you change a lesson's substance, update `reviewed` to today's date.

## Review process

1. Open a pull request with a short description of *what* changed and *why* (link a source for factual changes).
2. CI runs the tests and a strict build.
3. A maintainer reviews accuracy and clarity, usually within a week.

By contributing, you agree your content contributions are licensed under CC BY 4.0 and code under MIT.
Please follow the [Code of Conduct](CODE_OF_CONDUCT.md).
