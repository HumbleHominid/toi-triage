"""Tests for src/models/exonet.py."""

from __future__ import annotations

import pytest


def test_exonet_import() -> None:
    from toi_triage.models import exonet  # noqa: F401


def test_conv_block_raises_not_implemented() -> None:
    from toi_triage.models.exonet import ConvBlock

    with pytest.raises(NotImplementedError):
        ConvBlock(in_channels=1, out_channels=16, kernel_size=5)


def test_exonet_xs_raises_not_implemented() -> None:
    from toi_triage.models.exonet import ExoNetXS

    with pytest.raises(NotImplementedError):
        ExoNetXS()
