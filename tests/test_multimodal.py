"""Tests for src/models/multimodal.py."""

from __future__ import annotations

import pytest


def test_multimodal_import() -> None:
    from toi_triage.models import multimodal  # noqa: F401


def test_stellar_params_head_raises_not_implemented() -> None:
    from toi_triage.models.multimodal import StellarParamsHead

    with pytest.raises(NotImplementedError):
        StellarParamsHead()


def test_multimodal_model_raises_not_implemented() -> None:
    from toi_triage.models.multimodal import MultiModalModel

    with pytest.raises(NotImplementedError):
        MultiModalModel()
