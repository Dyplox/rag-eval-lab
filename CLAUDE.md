# rag-eval-lab

A small RAG system and the evals that keep it honest. See README.md for the goal and roadmap, and docs/adr for design decisions.

## Conventions

- Code, comments, docs, commits and PRs are written in English.
- Use uv for everything: `uv sync`, `uv run pytest`, `uv run ruff check .`, `uv run ruff format .`, `uv run mypy`.
- Before committing, all of these must pass: `uv run ruff check . && uv run ruff format --check . && uv run mypy && uv run pytest`.
- Types are strict (mypy `strict = true`); Pydantic models use `extra="forbid"`.
- Every change to `datasets/golden.jsonl` must keep `uv run rag-eval-lab validate datasets/golden.jsonl` green.
- Pull requests must not need API keys: LLM calls in tests go through the offline mode with recorded responses.
- Never commit `.env` or real API keys.
- Changes go through pull requests to `main`; update CHANGELOG.md under "Unreleased" and tick the roadmap in README.md when a milestone lands.
