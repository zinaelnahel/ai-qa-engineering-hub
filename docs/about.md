# About this hub

**AI QA Engineering Hub** is free, hands-on learning material about testing and evaluating AI systems, covering evals, quality, security and responsible AI. It is written for QA engineers moving into AI QA and for anyone interested in these topics. It is written and maintained by [Zina El Nahel](https://github.com/zinaelnahel), a Senior QA Engineer working on AI evaluation.

## What this is (and isn't)

This is **learning material, not a course or a certification**. It explains the ideas in plain language and connects them with interactive examples, but the ideas themselves come from practitioners and researchers. Every module ends with **References & further reading** pointing to the original sources, and the [Resources](resources.md) page collects the most important ones. Please read and cite the originals.

## Sister project

[CT-AI Quest](https://ct-ai-study-desk.vercel.app/) is a free study site for the ISTQB® Certified Tester AI Testing (CT-AI) exam. This hub covers the hands-on practice; CT-AI Quest covers the certificate.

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

## Quality & review

- Every lesson shows the date it was **last reviewed** and a **⚑ Report a problem** link.
- A weekly job checks every resource link and opens an issue when one breaks.
- Corrections are welcome: see the [contribution guide](https://github.com/zinaelnahel/ai-qa-engineering-hub/blob/main/CONTRIBUTING.md) and the [roadmap](https://github.com/zinaelnahel/ai-qa-engineering-hub/blob/main/ROADMAP.md).

## Licence

The learning content is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): you may reuse and adapt it, even commercially, as long as you credit **"AI QA Engineering Hub by Zina El Nahel"** and link back. The code is MIT-licensed. News items belong to their original publishers.
