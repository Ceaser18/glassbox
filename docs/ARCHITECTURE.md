# Glassbox architecture

Glassbox is an agent harness where every step is visible and every number is checked.
App 1 explains credit decisions: "why was applicant 17 declined, and what would flip it?"

## How a question flows

```
question ──► harness (loop, step budget, guardrails, trace log) ◄──► model (Fake → Hugging Face → Bedrock)
                │
                ▼
              tools (get_applicant, predict, explain, what_flips) ──► answer ──► evals check every number
```

## Core design rule

`apps/` holds the domain (credit). `harness/` holds the engine.
The engine never imports from `apps/`, so a new app can plug in without changing the engine.

## Project map

✅ built · 🔜 planned (episode)

```
glassbox/
├── pyproject.toml, uv.lock, .python-version  ✅ Ep 1   project setup (uv, Python 3.12, ruff, pytest)
├── README.md                                 ✅ Ep 1   pitch (full version Ep 7)
├── apps/
│   └── credit/                  # app 1: the lender
│       ├── data.py              ✅ Ep 1   load German Credit, add is_bad
│       ├── train.py             ✅ Ep 2   pipeline + logistic regression (test AUC 0.79)
│       ├── tools.py             ✅ Ep 3   get_applicant, predict, explain (+ build_registry Ep 4)
│       └── what_flips.py        🔜 Ep 5   smallest change that flips a decision
├── harness/                     # the engine, works for any domain
│   ├── tools.py                 ✅ Ep 4   Tool + ToolRegistry (unknown tool / bad args -> error dict)
│   ├── models.py                ✅ Ep 4   Model base class + FakeModel (HFModel Ep 6, BedrockModel Ep 8)
│   ├── loop.py                  ✅ Ep 4   agent loop + step budget
│   ├── guardrails.py            ✅ Ep 4   blocked columns and phrases
│   └── trace.py                 ✅ Ep 4   logs every step to a file
├── evals/
│   ├── cases.jsonl              🔜 Ep 5   30 test questions + expected facts
│   ├── grounding.py             🔜 Ep 5   "every number came from a tool" checker
│   └── run_evals.py             🔜 Ep 5   scores the agent
├── tests/                       ✅ Ep 3+  pytest (credit tools, registry)
├── docs/
│   ├── ARCHITECTURE.md          ✅ Ep 2   this file
│   ├── decisions/               🔜        one note per design problem
│   └── incidents/               ✅ Ep 3   postmortems (001: merge markers on main)
├── .github/workflows/
│   ├── checks.yml               ✅ Ep 3   ruff + train + pytest on every PR
│   └── evals.yml                🔜 Ep 7   evals gate on every PR
└── models/  (gitignored)                  saved model files, rebuilt by train.py
```

Season 2 adds: `api/` (FastAPI), `Dockerfile`, `docker-compose.yml`, `infra/` (AWS).

## Fairness rule

`age`, `personal_status` and `foreign_worker` are dropped before training and are never
given as a reason for a decline.