# 🧪 AI QA Engineering Hub

**Free, hands-on learning material on AI evals, quality, security and responsible AI, for QA engineers moving into AI QA and anyone interested, with references to the original research and practice.** An interactive learning site about **testing and evaluating AI systems**: error analysis, rubrics, LLM judges, RAG and agent evals, CI gates, red-teaming and AI regulation. It updates itself every day with new research, tool releases and articles.

**Live site:** https://ai-qa-engineering-hub.vercel.app/

## What's inside

- **11 learning modules** (including fairness & responsible AI), each with a TL;DR, Mermaid diagrams, a running example (the *Pedal & Volt* e-bike support bot), common mistakes, a quiz and curated links.
- **Modern, game-like UI**: dark-first "eval lab" design, progress tracking with XP and levels, done/up-next badges, confetti for perfect scores.
- **Interactive widgets** (vanilla JS, no tracking): non-determinism simulator, Cohen's kappa calculator, pass@k vs pass^k, McNemar test, LLM-judge TPR/TNR playground, retrieval metrics and an eval picker.
- **Practice labs**: a *bug-bash sandbox* (a simulated AI support bot with 10 hidden bugs and an exportable bug report), an *eval data lab* (upload a CSV of labelled results for pass rates with confidence intervals, failure-mode Pareto, per-group gaps, judge TPR/TNR and kappa), and a *starter kit* (an offline Python eval project with pytest gates, CI and three guided portfolio projects), also published as the GitHub template [ai-qa-eval-starter](https://github.com/zinaelnahel/ai-qa-eval-starter).
- **Quizzes that check every section**: each module's quiz covers all its sections, shuffles options, shows results per section and must be passed (80%) to complete the module.
- **Games**: *Spot the failure* (label 10 realistic traces) and a final quiz, with XP, levels and progress saved in your browser only.
- **Toolbox**: tools map, copy-paste templates (rubric, judge prompt, pytest eval) and a glossary.
- **Career track**: mock interview simulator, skills self-check, flashcards, a 90-day roadmap, CV help and portfolio ideas.
- **Daily news**: research, tool releases and articles about AI quality, links only.

## How the daily update works

`.github/workflows/update-news.yml` runs every day at 06:17 UTC:

1. `scripts/update_news.py` (Python standard library only) fetches the allowlisted feeds in `data/sources.json`: the arXiv API, GitHub release feeds of eval tools, and trusted blogs.
2. Items are kept if they match AI-quality keywords (tool releases are always kept), de-duplicated by URL and title, and limited to the last year.
3. It writes `data/news.json`, `docs/news/latest.json`, `docs/news/index.md` and `docs/news/archive.md`. Files are only rewritten when something changed, so there are no empty commits.
4. The workflow builds the site with `mkdocs build --strict` and pushes. Vercel redeploys on the push.

One failing feed never stops the others. To add a source, add an entry to `data/sources.json`.

## Run locally

```bash
pip install -r requirements-dev.txt
pytest -q                        # tests for the news updater
python scripts/update_news.py    # fetch news (needs internet)
mkdocs serve                     # http://127.0.0.1:8000
```

## Deploy

The repo includes `vercel.json` (install requirements, `mkdocs build --strict`, serve `site/`). Import the repo in Vercel once; every push to `main` deploys.

## Stack

Python · MkDocs Material · Mermaid · MathJax · vanilla JavaScript · GitHub Actions · Vercel

## Quality & maintenance

- **CI** runs the unit tests and a strict build (broken internal links fail) on every push.
- A **weekly link check** (`scripts/check_links.py`) opens an issue when a resource link breaks.
- Every lesson shows a **last reviewed** date and a **Report a problem** link.
- See the [roadmap](ROADMAP.md) for what's next.

## Contributing

Corrections and resource suggestions are very welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and use the issue templates. Learning content is written by hand; news is collected automatically and only links to the original sources.

## License

- **Content** (`docs/`, except auto-collected news): [CC BY 4.0](LICENSE-CONTENT.md): reuse and adapt freely with credit.
- **Code**: [MIT](LICENSE).
