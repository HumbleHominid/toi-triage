"""Tests for src/eval/operational.py."""

from __future__ import annotations

import pytest

from toi_triage.eval import operational


def test_top_n_precision_raises_not_implemented() -> None:
    with pytest.raises(NotImplementedError):
        operational.top_n_precision(None, None)  # type: ignore[arg-type]


def test_retrospective_table_raises_not_implemented() -> None:
    with pytest.raises(NotImplementedError):
        operational.retrospective_table(None, None)  # type: ignore[arg-type]


def test_rank_unvetted_tois_raises_not_implemented() -> None:
    with pytest.raises(NotImplementedError):
        operational.rank_unvetted_tois(None, None)  # type: ignore[arg-type]
