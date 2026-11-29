from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from rag_eval_lab.dataset import Category, DatasetError, GoldenItem, load_golden

REPO_ROOT = Path(__file__).resolve().parents[1]


def _item(**overrides: Any) -> dict[str, Any]:
    item: dict[str, Any] = {
        "id": "sample-item",
        "category": "factual",
        "question": "What does this repository test?",
        "expected_answer": "It tests a small RAG system.",
        "expected_sources": ["rag-eval-lab/README.md"],
    }
    item.update(overrides)
    return item


def _write(tmp_path: Path, *lines: str) -> Path:
    path = tmp_path / "golden.jsonl"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def test_the_committed_golden_dataset_is_valid() -> None:
    items = load_golden(REPO_ROOT / "datasets" / "golden.jsonl")

    assert len(items) >= 4
    assert {item.category for item in items} >= {
        Category.FACTUAL,
        Category.MULTI_HOP,
        Category.OUT_OF_DOMAIN,
    }


def test_loads_items_and_skips_blank_lines(tmp_path: Path) -> None:
    path = _write(tmp_path, json.dumps(_item()), "", json.dumps(_item(id="second-item")))

    items = load_golden(path)

    assert [item.id for item in items] == ["sample-item", "second-item"]
    assert items[0].language == "en"


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        ({"id": "Not A Slug"}, "id"),
        ({"category": "trivia"}, "category"),
        ({"language": "fr"}, "language"),
        ({"expected_sources": []}, "need at least one expected source"),
        ({"category": "out_of_domain"}, "must not list expected_sources"),
        ({"unexpected": "field"}, "unexpected"),
    ],
)
def test_rejects_invalid_items(tmp_path: Path, overrides: dict[str, Any], message: str) -> None:
    path = _write(tmp_path, json.dumps(_item(**overrides)))

    with pytest.raises(DatasetError, match=message):
        load_golden(path)


def test_reports_the_line_of_invalid_json(tmp_path: Path) -> None:
    path = _write(tmp_path, json.dumps(_item()), "{not json")

    with pytest.raises(DatasetError, match=r"golden\.jsonl:2: invalid JSON"):
        load_golden(path)


def test_rejects_duplicate_ids(tmp_path: Path) -> None:
    path = _write(tmp_path, json.dumps(_item()), json.dumps(_item()))

    with pytest.raises(DatasetError, match="duplicate id 'sample-item' \\(first on line 1\\)"):
        load_golden(path)


def test_rejects_missing_and_empty_files(tmp_path: Path) -> None:
    with pytest.raises(DatasetError, match="file not found"):
        load_golden(tmp_path / "missing.jsonl")

    with pytest.raises(DatasetError, match="the dataset is empty"):
        load_golden(_write(tmp_path, ""))


def test_items_are_immutable() -> None:
    item = GoldenItem.model_validate(_item())

    with pytest.raises(ValueError, match="frozen"):
        item.question = "changed"  # type: ignore[misc]
