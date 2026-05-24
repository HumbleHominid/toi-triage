"""Tests for src/models/astronet.py."""

from __future__ import annotations

import pytest


def test_astronet_import() -> None:
    from toi_triage.models import astronet  # noqa: F401


def test_conv_block_raises_not_implemented() -> None:
    from toi_triage.models.astronet import ConvBlock

    with pytest.raises(NotImplementedError):
        ConvBlock(in_channels=1, out_channels=16, kernel_size=5)


def test_astronet_raises_not_implemented() -> None:
    from toi_triage.models.astronet import Astronet

    with pytest.raises(NotImplementedError):
        Astronet()
