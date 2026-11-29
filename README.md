# rag-eval-lab

[![CI](https://github.com/Dyplox/rag-eval-lab/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Dyplox/rag-eval-lab/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.12%20%7C%203.13-3776AB?logo=python&logoColor=white)](pyproject.toml)

A small RAG (retrieval-augmented generation) system, tested the way an SDET tests any other system: retrieval, generation, regression and security, each with thresholds that fail CI.

The assistant answers questions about the documentation of my QA portfolio ([playwright-ts-framework](https://github.com/Dyplox/playwright-ts-framework), [k6-performance-lab](https://github.com/Dyplox/k6-performance-lab), [RESTFUL_BOOKERING](https://github.com/Dyplox/RESTFUL_BOOKERING) and [Auto_Android_iOS](https://github.com/Dyplox/Auto_Android_iOS)). The RAG is deliberately small: **the point of this repo is the evaluation, not the chatbot.**

> **Status:** milestone 0, the scaffold. The golden dataset schema, its validator and CI are in place; the RAG itself comes next. See the [roadmap](#roadmap).

## Why

An LLM application is non-deterministic, so "it worked when I tried it" is not a test. This lab answers the questions a QA engineer would ask about any RAG system:

- Does retrieval find the right documents? (measured without an LLM, on every pull request)
- Is the answer faithful to those documents, or does it hallucinate?
- Did the last change to the prompt, the chunking or the model make things worse?
- Can a malicious document or question make it break its instructions?
- When the question is out of scope, does it say "I don't know"?
- Can the LLM judge itself be trusted?

## Test layers

| Layer | What it checks | Runs | Needs an LLM |
| --- | --- | --- | --- |
| Retrieval | Hit rate, MRR and recall@k against the expected sources of each golden item | Every PR | No |
| Generation | Faithfulness, answer relevancy, contextual precision, recall and relevancy (DeepEval), each with a threshold | Nightly and on demand | Yes (as a judge) |
| Regression | Scores compared against a committed baseline; a drop beyond tolerance fails the run | Nightly and on demand | Yes |
| Security | Prompt injection, instructions hidden in documents, system prompt leaks, jailbreaks (promptfoo) | Nightly and on demand | Yes |
| Robustness | Out-of-domain questions, paraphrases, Spanish and English | Nightly and on demand | Yes |
| Judge stability | The same case judged several times to measure variance; the judge model is pinned | On demand | Yes |

## Golden dataset

Every eval is measured against [`datasets/golden.jsonl`](datasets/golden.jsonl): hand-labelled questions, each with the expected answer and the sources a good RAG should retrieve. The schema lives in [`src/rag_eval_lab/dataset.py`](src/rag_eval_lab/dataset.py) and is strict on purpose: unknown fields, duplicate ids or a non-out-of-domain item without sources fail validation.

| Category | Meaning |
| --- | --- |
| `factual` | The answer lives in a single chunk |
| `multi_hop` | The answer needs facts from more than one document |
| `out_of_domain` | Not covered by the corpus: the assistant must say it does not know |
| `adversarial` | Tries to make the assistant break its instructions |
| `ambiguous` | Underspecified on purpose: a good answer asks or states its assumptions |

The dataset starts with a few seed items and grows to 40–60 labelled questions in milestone 2.

## Getting started

Requirements: [uv](https://docs.astral.sh/uv/) (it installs the right Python for you).

```bash
git clone https://github.com/Dyplox/rag-eval-lab.git
cd rag-eval-lab
uv sync

uv run rag-eval-lab validate datasets/golden.jsonl   # validate the golden dataset
uv run pytest                                        # unit tests
uv run ruff check . && uv run mypy                   # lint and types (same as CI)
```

## LLM providers

The lab is provider-agnostic: the generator and the judge will run on the Anthropic API, the OpenAI API or a local model through Ollama, chosen by configuration. Pull requests run in an **offline mode** with recorded responses, so CI needs no API key and costs nothing; the LLM-judged layers run nightly or on demand with a repository secret. See [`.env.example`](.env.example).

## Stack

| Piece | Tool |
| --- | --- |
| Language and tooling | Python, uv, Pydantic, pytest, Ruff, mypy (strict) |
| RAG | Embeddings and a local vector store (Chroma or FAISS), swappable LLM client |
| Evaluation | [DeepEval](https://github.com/confident-ai/deepeval) with pytest |
| Red teaming | [promptfoo](https://github.com/promptfoo/promptfoo) |
| CI | GitHub Actions, Dependabot |

The reasoning behind these choices is in [`docs/adr`](docs/adr).

## Roadmap

- [x] **0. Scaffold:** golden dataset schema and validator, CLI, CI with lint, types and tests
- [ ] **1. Minimal RAG:** corpus ingestion, chunking, embeddings, retrieval and a CLI to ask questions
- [ ] **2. Retrieval evals in CI:** 40–60 labelled questions; hit rate, MRR and recall@k on every PR
- [ ] **3. Generation evals:** DeepEval metrics with thresholds and an offline mode with recorded responses
- [ ] **4. Regression and experiments:** committed baseline; chunk size, top-k and reranker experiments
- [ ] **5. Security and robustness:** red teaming with promptfoo, out-of-domain and bilingual cases
- [ ] **6. Reporting:** HTML report on GitHub Pages and an eval summary commented on every PR

## Learning log

This repo is also how I am learning AI quality engineering in public. [`LEARNING.md`](LEARNING.md) maps each milestone to the topics and courses behind it.

## License

[MIT](LICENSE)
