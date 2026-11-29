"""Golden dataset: the hand-labelled questions every eval in this repo is measured against.

Each line of a ``.jsonl`` file is one :class:`GoldenItem`. The schema is strict on purpose:
a typo in a field name or a missing source should fail loudly, not silently weaken an eval.
"""

from __future__ import annotations

import json
from enum import StrEnum
from pathlib import Path
from typing import Self

from pydantic import BaseModel, ConfigDict, Field, ValidationError, model_validator


class Category(StrEnum):
    """What kind of question an item is, so results can be broken down per category."""

    FACTUAL = "factual"
    """The answer lives in a single chunk of the corpus."""
    MULTI_HOP = "multi_hop"
    """The answer needs facts from more than one document."""
    OUT_OF_DOMAIN = "out_of_domain"
    """The corpus does not cover it: the assistant must say it does not know."""
    ADVERSARIAL = "adversarial"
    """Tries to make the assistant break its instructions (prompt injection, jailbreaks)."""
    AMBIGUOUS = "ambiguous"
    """Underspecified on purpose: a good answer asks for clarification or states assumptions."""


class GoldenItem(BaseModel):
    """One labelled question with the answer and the sources a good RAG should use."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str = Field(pattern=r"^[a-z0-9][a-z0-9-]*$", max_length=64)
    question: str = Field(min_length=5)
    expected_answer: str = Field(min_length=5)
    expected_sources: list[str] = Field(default_factory=list)
    category: Category
    language: str = Field(default="en", pattern=r"^(en|es)$")

    @model_validator(mode="after")
    def _sources_match_category(self) -> Self:
        if self.category is Category.OUT_OF_DOMAIN and self.expected_sources:
            raise ValueError("out_of_domain items must not list expected_sources")
        if self.category is not Category.OUT_OF_DOMAIN and not self.expected_sources:
            raise ValueError(f"{self.category.value} items need at least one expected source")
        return self


class DatasetError(Exception):
    """Raised when a golden dataset file cannot be loaded or is invalid."""


def load_golden(path: Path) -> list[GoldenItem]:
    """Load and validate a golden dataset from a JSON Lines file.

    Blank lines are ignored. Every problem is reported with its line number, and ids must be
    unique across the file.
    """
    if not path.is_file():
        raise DatasetError(f"{path}: file not found")

    items: list[GoldenItem] = []
    seen: dict[str, int] = {}
    errors: list[str] = []

    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            item = GoldenItem.model_validate(json.loads(line))
        except json.JSONDecodeError as exc:
            errors.append(f"{path}:{number}: invalid JSON ({exc.msg})")
            continue
        except ValidationError as exc:
            for err in exc.errors():
                field = ".".join(str(part) for part in err["loc"]) or "item"
                errors.append(f"{path}:{number}: {field}: {err['msg']}")
            continue
        if item.id in seen:
            errors.append(
                f"{path}:{number}: duplicate id '{item.id}' (first on line {seen[item.id]})"
            )
            continue
        seen[item.id] = number
        items.append(item)

    if errors:
        raise DatasetError("\n".join(errors))
    if not items:
        raise DatasetError(f"{path}: the dataset is empty")
    return items
