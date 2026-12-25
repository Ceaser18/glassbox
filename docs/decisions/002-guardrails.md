# ADR 002: Output Guardrails via App-Supplied Word List

## Problem
Even though our credit tools hide protected columns (`age`, `personal_status`, `foreign_worker`), the model can still mention them in its final answer—either by hallucinating from pre-training, inferring them from other features, or echoing what the user typed. We cannot return non-compliant decline reasons to users, and we do not want a bad answer to crash the whole evaluation run.

## Decision
Add a lightweight whole-word check (`check_answer`) on the model's final answer inside `harness/loop.py`. The `blocked_words` list is defined in the app (`apps/credit/tools.py`) and passed into `run()` rather than hardcoded inside `harness/`. If a blocked word is found, `run()` returns a structured `{"status": "blocked", "reason": "protected_attribute", "words": hits, "steps": step}` result.

## Why
- Keeps `harness/` generic and domain-agnostic so other apps can plug in their own policy lists.
- Whole-word matching (stripping punctuation and lowercasing) avoids false positives on substrings like `"age"` inside `"average"` or `"percentage"`.
- Returning a structured blocked status instead of raising keeps batch runs and evals moving cleanly.

## Trade-off
A static word list only catches exact matches. Paraphrases and indirect proxies (e.g., *"too old"*, *"retired"*, or *"recently immigrated"*) slip right past it. We accept this for now so v1 stays small and fast; an LLM judge and red-team eval suite will be added in Season 3 to catch semantic violations.