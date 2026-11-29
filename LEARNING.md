# Learning log

This repo is built while I study AI quality engineering. Each milestone has the topics it needs and the resources I use for them, so the code and the learning move together.

The full curriculum (18 modules across four roles: AI Quality / Evals Engineer, AI Engineer, Forward Deployed Engineer and ML Engineer) lives outside this repo; the modules below are the ones this project covers.

## Study map

| Milestone | Module | Topics | Resources |
| --- | --- | --- | --- |
| 0. Scaffold | T1. Python for AI | Typing, Pydantic, uv, pytest | [Pydantic](https://docs.pydantic.dev), [uv](https://docs.astral.sh/uv/), [pytest](https://docs.pytest.org) |
| 1. Minimal RAG | T2. LLM fundamentals | Tokens, embeddings, context window, sampling, cost and latency | [Hugging Face LLM Course](https://huggingface.co/learn/llm-course), *AI Engineering* by Chip Huyen (ch. 1–2) |
| 1. Minimal RAG | T3. LLM APIs | Messages, structured outputs, tool calling, streaming, prompt caching | [Anthropic Academy](https://anthropic.skilljar.com/), [OpenAI Cookbook](https://cookbook.openai.com) |
| 1. Minimal RAG | T5. RAG | Chunking, embeddings, vector stores, hybrid search, reranking | [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) (modules 1–2), *AI Engineering* (ch. 6) |
| 2. Retrieval evals | T6. LLM evals | Error analysis, golden datasets, hit rate, MRR | [Evals FAQ](https://hamel.dev/blog/posts/evals-faq/) by Hamel Husain and Shreya Shankar, LLM Zoomcamp (evaluation module) |
| 3. Generation evals | T6. LLM evals | LLM-as-a-judge, faithfulness, relevancy, offline vs online | [DeepEval](https://github.com/confident-ai/deepeval), *Evals for AI Engineers* (O'Reilly), *AI Engineering* (ch. 3–4) |
| 3. Generation evals | T4. Prompt and context engineering | Clear instructions, examples, prompt versioning | [Anthropic prompt engineering tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial) |
| 4. Regression | E1. Applied statistics | Confidence intervals, sample size, significance, judge variance | [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640) |
| 5. Security | T8. LLM security | Prompt injection, sensitive data leaks, excessive agency, red teaming | [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/), [promptfoo red teaming](https://www.promptfoo.dev/docs/red-team/) |
| 6. Reporting | T9. Observability | Traces, costs, evals in production | LLM Zoomcamp (monitoring module), [Langfuse](https://langfuse.com/docs) |
| All | T10. Technical English | Everything in this repo is written in English | [EF SET](https://www.efset.org) to measure progress |

## Progress

- [x] T1. Python for AI: scaffold, strict Pydantic schema, typed CLI, tests
- [ ] T2. LLM fundamentals
- [ ] T3. LLM APIs
- [ ] T4. Prompt and context engineering
- [ ] T5. RAG
- [ ] T6. LLM evals
- [ ] E1. Applied statistics
- [ ] T8. LLM security
- [ ] T9. Observability

## Notes

What I learn while building each milestone goes here: one short entry per week, with the date, what I studied and what changed in the repo because of it.

### 2026-11-28 — Milestone 0

- Set up the project with uv, strict mypy and Ruff, the same quality bar as my other repos.
- Designed the golden dataset schema first, before any RAG code: the evals define what "good" means, so they come first.
- Next: LLM fundamentals (T2) and the first ingestion of the corpus (milestone 1).
