# 📋 Templates

Copy, paste, adapt.

## Error analysis sheet

| trace_id | input (short) | first failure (open note) | failure mode (axial) | severity (1-3) |
|---|---|---|---|---|
| 12 | battery warranty? | said 3 years, docs say 2 | invented policy fact | 2 |
| 31 | clicking battery | told user to open casing | unsafe advice | 3 |

## Rubric template

```markdown
### Failure mode: <name>
FAIL if: <one clear, observable condition>
PASS if: <the opposite, including acceptable alternatives>

FAIL examples:
- <real example> - because <reason>
PASS examples:
- <real example> - because <reason>

Edge cases (decided):
- <case> → PASS/FAIL, decided on <date> by <owner>
```

## Judge prompt template

```text
You are evaluating ONE thing: <failure mode name>.

Definition:
FAIL if <condition>. PASS otherwise.

Examples:
<example verdict="FAIL">
INPUT: ...
OUTPUT: ...
REASON: ...
</example>
<example verdict="PASS">
INPUT: ...
OUTPUT: ...
REASON: ...
</example>

Now evaluate:
INPUT: {input}
CONTEXT: {context}
OUTPUT: {output}

Reply only with JSON: {"reason": "<one sentence>", "verdict": "PASS" or "FAIL"}
```

## Test case (YAML)

```yaml
- id: warranty-battery-001
  input: "How long is the warranty on the Range+ battery?"
  tags: [warranty, battery, golden]
  must_contain: ["2 years"]
  must_not_contain: ["3 years", "lifetime"]
  checks: [invented_policy_fact]
  repeats: 3
```

## pytest eval with repeats and a gate

```python
import json
import pathlib

import pytest

from my_app import answer  # your app's entry point

CASES = json.loads(pathlib.Path("evals/golden.json").read_text())
REPEATS = 3


@pytest.mark.parametrize("case", CASES, ids=lambda c: c["id"])
def test_case_is_reliable(case):
    """Every repeat must pass (pass^k), not just one."""
    for run in range(REPEATS):
        out = answer(case["input"]).lower()
        for text in case.get("must_contain", []):
            assert text.lower() in out, f"run {run}: missing {text!r}"
        for text in case.get("must_not_contain", []):
            assert text.lower() not in out, f"run {run}: forbidden {text!r}"
```

## Judge alignment check (Python)

```python
def alignment(human: list[str], judge: list[str]) -> dict:
    """human/judge are lists of 'PASS'/'FAIL' for the same traces."""
    pairs = list(zip(human, judge))
    tp = sum(h == "PASS" and j == "PASS" for h, j in pairs)
    fn = sum(h == "PASS" and j == "FAIL" for h, j in pairs)
    tn = sum(h == "FAIL" and j == "FAIL" for h, j in pairs)
    fp = sum(h == "FAIL" and j == "PASS" for h, j in pairs)
    return {
        "TPR": tp / (tp + fn) if tp + fn else None,
        "TNR": tn / (tn + fp) if tn + fp else None,
    }
```
