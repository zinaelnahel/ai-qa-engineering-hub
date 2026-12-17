# About this hub

**AI QA Engineering Hub** is a free, open learning site about testing and evaluating AI systems, built by [Zina El Nahel](https://github.com/zinaelnahel), a Senior QA Engineer working on AI evaluation.

## How it stays up to date

```mermaid
flowchart LR
    CRON["⏰ GitHub Action<br/>every day 06:17 UTC"] --> PY["🐍 scripts/update_news.py"]
    PY --> F1[arXiv API]
    PY --> F2[GitHub releases<br/>of eval tools]
    PY --> F3[Trusted blogs<br/>RSS / Atom]
    F1 & F2 & F3 --> FIL["Filter: relevance keywords,<br/>dedupe, age limit"]
    FIL --> OUT["news/index.md, archive,<br/>latest.json, data/news.json"]
    OUT --> GIT["Commit to main"]
    GIT --> VER["▲ Vercel rebuilds<br/>the site"]
```

- **Only allowlisted sources** are fetched. Nothing is summarised by an AI - the site shows titles and links, so you always read the original.
- **Relevance filter**: items must mention evaluation, testing, benchmarks, red-teaming, guardrails, hallucination or similar topics. Tool releases are always included.
- **Learning modules** are written and reviewed by hand. When news shows something important has changed, the module gets updated.

## Built with

Python · [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) · Mermaid diagrams · vanilla JavaScript widgets · GitHub Actions · Vercel. Your progress is stored only in your browser.

## Contribute

Found a mistake or a great resource? Open an issue or pull request on [GitHub](https://github.com/zinaelnahel/ai-qa-engineering-hub).
