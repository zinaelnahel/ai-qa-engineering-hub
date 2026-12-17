# 🏆 Final boss quiz

Thirteen questions across the modules. Score 10+ and you're ready to talk evals in an interview.

<div data-widget="quiz" data-quiz="final">
<script type="application/json">
[
 {"q": "You join a team with an LLM feature and no evals. What's your first step?",
  "options": ["Install an eval framework and enable all metrics", "Read ~100 real traces and note failures", "Write a 1-5 quality rubric", "Fine-tune the model"],
  "answer": 1, "why": "Error analysis first. Metrics should come from observed failures."},
 {"q": "Raw agreement 94%, kappa 0.15. Most likely?",
  "options": ["Great rubric", "Reviewers agree mostly by chance; failures are labelled inconsistently", "Calculation error", "Too many reviewers"],
  "answer": 1, "why": "High base rate of PASS inflates raw agreement. Kappa shows the real story."},
 {"q": "A bot is 90% correct per run. Three users ask the same thing. Chance all get a correct answer?",
  "options": ["~99.9%", "90%", "~73%", "30%"],
  "answer": 2, "why": "pass^3 = 0.9³ ≈ 0.73."},
 {"q": "New prompt: 6 cases fixed, 1 broken on 120 paired cases. Next step?",
  "options": ["Ship - it's clearly better", "Run a paired test (McNemar) and consider more cases", "Average the scores", "Ignore broken cases"],
  "answer": 1, "why": "Check if the difference could be luck using the discordant pairs."},
 {"q": "RAG: right document retrieved, answer still wrong. Fix what?",
  "options": ["Chunking", "Embeddings", "Generation (prompt, model, grounding instructions)", "The vector DB"],
  "answer": 2, "why": "Retrieval worked; generation failed."},
 {"q": "Your judge: TPR 0.98, TNR 0.40. Meaning?",
  "options": ["Excellent judge", "Misses most real failures", "Flags too many good answers", "Needs more tokens"],
  "answer": 1, "why": "TNR 0.40 means 60% of human-labelled failures pass the judge."},
 {"q": "Agent says 'refund issued'. Best check?",
  "options": ["LLM judge on the message", "Verify the refund exists in the system/tool log", "Check politeness", "Count steps"],
  "answer": 1, "why": "End-state checks with code catch claimed-but-not-done actions."},
 {"q": "Best way to test multi-turn behaviour at scale?",
  "options": ["Only single-turn tests", "Simulated users with personas and goals, plus reading transcripts", "Load testing", "Random strings"],
  "answer": 1, "why": "Simulated users generate realistic conversations; humans keep them honest."},
 {"q": "Why pin model versions in eval runs?",
  "options": ["Lower cost", "Reproducibility - providers may change behaviour under one name", "Faster", "Required by OWASP"],
  "answer": 1, "why": "Without pinning, you can't explain result changes."},
 {"q": "Hidden instruction in a web page the agent browses = ?",
  "options": ["Jailbreak", "Indirect prompt injection", "Data poisoning", "Hallucination"],
  "answer": 1, "why": "Attacks via content the app reads are indirect prompt injection."},
 {"q": "Which is a high-risk use case under the EU AI Act?",
  "options": ["Spam filter", "Video game NPC", "CV screening for hiring", "Grammar checker"],
  "answer": 2, "why": "Employment-related AI is listed as high-risk."},
 {"q": "Your bot answers 94% correctly overall but only 71% for customers writing in simple English. What do you report?",
  "options": ["94%, the overall number", "The per-group results, with the gap as a finding and its own gate", "Nothing, it's above 70%", "Retrain the model"],
  "answer": 1, "why": "Disaggregated evaluation: an average can hide a quality-of-service harm for one group."},
 {"q": "Production failure found. What now?",
  "options": ["Fix and forget", "Fix, add it as a regression case, and check how often it happens", "Blame the model", "Raise temperature"],
  "answer": 1, "why": "The flywheel: production failures make your test suite stronger."}
]
</script>
</div>

Want more? Try [Spot the failure](spot-the-failure.md) or check the [interview guide](../career/interview.md).
