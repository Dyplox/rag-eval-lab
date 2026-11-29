from __future__ import annotations

from pathlib import Path

import pytest

from rag_eval_lab import __version__
from rag_eval_lab.cli import main

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_validate_prints_a_summary_per_category(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["validate", str(REPO_ROOT / "datasets" / "golden.jsonl")])

    out = capsys.readouterr().out
    assert exit_code == 0
    assert "valid items" in out
    assert "out_of_domain: 1" in out


def test_validate_fails_with_a_readable_error(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    broken = tmp_path / "broken.jsonl"
    broken.write_text("{not json\n", encoding="utf-8")

    exit_code = main(["validate", str(broken)])

    assert exit_code == 1
    assert "broken.jsonl:1: invalid JSON" in capsys.readouterr().err


def test_version_flag(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exit_info:
        main(["--version"])

    assert exit_info.value.code == 0
    assert __version__ in capsys.readouterr().out
