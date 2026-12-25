# 001: Step budget for the agent loop

## Problem
If the agent loop uses `while True` and the model never returns a final answer (for example, it gets stuck calling `predict` over and over), the run hangs forever. Once connected to a real LLM, every step is a paid API call, so a runaway loop also burns through money.

## Decision
Use a `for` loop capped at `max_steps = 6`. When the cap is hit, `run()` returns a structured stop dict (`{"status": "stopped", "steps": 6, ...}`) instead of crashing or returning `None`.

## Why (what goes wrong without it)
- Without a cap, a stuck model hangs the app and racks up unbounded API costs.
- If we crashed on hitting the cap, one bad question would abort the entire 30-case eval run.
- If we returned `None`, callers wouldn't know why the run ended.
- Returning a structured `stopped` result lets the user see a clear message, evals score it cleanly as a failure, and the trace show where it stopped.

## Trade-off (what we give up)
A hard question that genuinely needs 7 or more steps gets cut off before it can finish. We accept that for now because the happy path takes 3 steps (`predict` → `explain` → `answer`), so 6 leaves room for retries and extra tool calls while keeping runaway loops short.