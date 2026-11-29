# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Project scaffold with uv, Ruff, strict mypy and pytest.
- Golden dataset schema (`GoldenItem`, five categories) with a validator that reports every problem with its line number.
- `rag-eval-lab validate` command and four seed items in `datasets/golden.jsonl`.
- CI on GitHub Actions (lint, format, types, tests with coverage, dataset validation) and Dependabot.
- ADR 0001 on scope, corpus and tooling, and the learning log.
