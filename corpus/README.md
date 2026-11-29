# Corpus

The documents the RAG answers from. Milestone 1 adds an ingestion script that copies them here from these public repositories, all under the MIT license:

| Repository | Documents |
| --- | --- |
| [playwright-ts-framework](https://github.com/Dyplox/playwright-ts-framework) | `README.md`, `docs/adr/*.md` |
| [k6-performance-lab](https://github.com/Dyplox/k6-performance-lab) | `README.md` |
| [RESTFUL_BOOKERING](https://github.com/Dyplox/RESTFUL_BOOKERING) | `README.md`, `docs/CONTEXTO.md` |
| [Auto_Android_iOS](https://github.com/Dyplox/Auto_Android_iOS) | `README.md` |

Each ingested file keeps its source path (for example `k6-performance-lab/README.md`), which is the value golden items use in `expected_sources`.
