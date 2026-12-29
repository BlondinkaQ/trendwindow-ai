# TrendWindow AI

Open-source hybrid ML & open-weights LLM engine for predicting optimal content publishing windows based on category, country, trend lifecycle, and audience signals.

## Architecture Overview

TrendWindow AI separates deterministic timing prediction from natural-language reasoning:

1. **Scoring & ML Layer** — predicts top publishing time windows, confidence scores, and feature attributions from structured signals (`category`, `country`, `timezone`, `trend_lifecycle`, `audience_segment`, `competition_density`).
2. **Open-Weights LLM Layer** — transforms structured predictions into actionable explanations and content positioning recommendations (with optional LoRA fine-tuning).
3. **Pluggable Data Interface** — runs publicly on synthetic/anonymized data via `DataSourceAdapter`, keeping production data sources decoupled.

## Engineering Roadmap

Each milestone is built and reviewed as a self-contained Pull Request with CI guardrails, tests, and architecture records.

| Milestone | Scope | Status | PR |
|---|---|---|---|
| **01. Engineering Guardrails & AI Review** | `CLAUDE.md`, `ruff`, `mypy` (strict), `pre-commit`, CI & automated PR review | Planned | — |
| **02. Verification-First Core** | Pydantic domain contracts, timezone-safe scoring core, `make check`, unit/edge-case tests | Planned | — |
| **03. Spec-Driven ML Predictor** | `docs/specs/`, LightGBM pipeline on synthetic dataset, `/v1/recommend-window` API | Planned | — |
| **04. Modular Architecture** | Modular monolith boundaries, `docs/adr/`, Redis caching, PostgreSQL persistence | Planned | — |
| **05. In-House LLM & Evals** | Open-weights LLM integration, LoRA training pipeline, automated `evals/` suite | Planned | — |

## License

MIT
