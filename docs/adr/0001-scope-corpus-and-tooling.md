# ADR 0001: Scope, corpus and evaluation tooling

- **Status:** accepted
- **Date:** 2026-11-28

## Context

This repo exists to show how to evaluate an LLM application with the same rigour as any other system under test. That needs a system under test (a RAG), a corpus it answers from, a labelled dataset, and tools to measure retrieval, generation and security. CI has to stay fast and free on pull requests, even though most LLM evals call a paid model.

## Decisions

1. **The RAG is small; the evaluation is the product.** No framework-heavy chatbot: a minimal, readable pipeline whose behaviour is easy to reason about when an eval fails.
2. **Corpus: the documentation of my own repositories** (READMEs and ADRs of playwright-ts-framework, k6-performance-lab, RESTFUL_BOOKERING and Auto_Android_iOS). I own it under the MIT license, so it can be redistributed here, and I know the domain well enough to label expected answers. Third-party documentation such as Toolshop's was ruled out because its license does not allow redistribution.
3. **The golden dataset comes first and is strict.** A Pydantic schema with forbidden extra fields, unique ids and category rules, validated in CI, so a malformed item cannot silently weaken an eval.
4. **Retrieval is measured without an LLM** (hit rate, MRR, recall@k against expected sources) and runs on every pull request: deterministic, fast and free.
5. **Generation is measured with DeepEval**, which runs evals as pytest-style assertions that fail the build, matching how the rest of my test suites work.
6. **Red teaming uses promptfoo**, which is MIT-licensed and built for adversarial testing in CI.
7. **Ragas is optional**, not a core dependency: it has many RAG metrics, but its release activity slowed down during 2026.
8. **Provider-agnostic LLM client** (Anthropic, OpenAI or a local model through Ollama) with an offline mode that replays recorded responses on pull requests. The judge model is pinned, because changing the judge changes the scores even when the system does not change.

## Consequences

- Pull requests stay green without secrets; LLM-judged layers run nightly or on demand.
- Results are only as good as the golden dataset, so growing and reviewing it is part of every milestone.
- Swapping the generator or the judge is a configuration change, which makes model comparisons a first-class experiment.
