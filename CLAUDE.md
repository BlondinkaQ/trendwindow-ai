# TrendWindow AI — Engineering & Review Rules

## Architecture Principles
- **Hybrid separation of concerns:** deterministic time-window scoring and predictions live in the ML/scoring layer; the open-weights LLM layer only explains and contextualizes structured predictions. Never ask an LLM to compute timezones, scores, or dates.
- **Public core, private data:** keep data ingestion behind an abstract `DataSourceAdapter`. Never commit raw production dumps, credentials, or proprietary scraping targets.
- **Modular boundaries:** keep modules small, cohesive, and typed via explicit Pydantic contracts so changes stay isolated.

## Code Standards (Python 3.11+)
- Strict typing everywhere (`mypy --strict` must pass with zero ignores unless justified in a comment).
- All timestamps must be timezone-aware (`datetime` with `zoneinfo.ZoneInfo` or UTC); never use naive `datetime.now()`.
- Prefer pure functions for scoring/feature logic so they are trivial to unit-test.
- Never silently swallow exceptions; raise explicit domain errors.

## Verification-First Workflow
- Every new feature or bugfix requires unit tests covering the happy path and key edge cases (e.g., DST transitions, invalid country/timezone codes, missing signals).
- Run `make check` (`ruff` + `mypy` + `pytest`) before committing.

## AI Code Review Checklist
When reviewing a Pull Request, focus on:
1. **Correctness & Edge Cases:** timezone handling, boundary values, off-by-one hour/day bugs.
2. **Architecture Boundaries:** leaking ML math into LLM prompts or coupling domain logic to infrastructure.
3. **Contracts & Types:** missing validation, loose `Any` types, unverified external inputs.
4. **Test Quality:** whether tests actually verify behavior rather than mirroring implementation.
Be concise, cite exact file paths and line numbers, and skip style nitpicks handled by `ruff`.
