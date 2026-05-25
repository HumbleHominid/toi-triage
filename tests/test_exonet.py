"""Tests for src/models/exonet.py."""

from __future__ import annotations

import pytest
import torch


def test_exonet_import() -> None:
    from toi_triage.models import exonet  # noqa: F401


def test_conv_block_raises_not_implemented() -> None:
    # Kept for historical compatibility — ConvBlock is now implemented.
    from toi_triage.models.exonet import ConvBlock
    block = ConvBlock(in_channels=1, out_channels=16, kernel_size=5)
    assert block is not None


def test_exonet_xs_raises_not_implemented() -> None:
    # Kept for historical compatibility — ExoNetXS is now implemented.
    from toi_triage.models.exonet import ExoNetXS
    model = ExoNetXS()
    assert model is not None


# --- ConvBlock ---

def test_conv_block_output_shape_with_pool() -> None:
    from toi_triage.models.exonet import ConvBlock
    block = ConvBlock(1, 16, kernel_size=5, pool_size=2, pool=True)
    x = torch.zeros(2, 1, 100)
    out = block(x)
    assert out.shape == (2, 16, 50)


def test_conv_block_output_shape_no_pool() -> None:
    from toi_triage.models.exonet import ConvBlock
    block = ConvBlock(1, 16, kernel_size=5, pool=False)
    x = torch.zeros(2, 1, 100)
    out = block(x)
    assert out.shape == (2, 16, 100)


# --- ConvBranch ---

def test_conv_branch_global_embed_dim() -> None:
    from toi_triage.models.exonet import ConvBranch
    branch = ConvBranch(in_channels=1, conv_filters=[16, 16, 32])
    assert branch.embed_dim == 32


def test_conv_branch_local_embed_dim() -> None:
    from toi_triage.models.exonet import ConvBranch
    branch = ConvBranch(in_channels=1, conv_filters=[16, 16])
    assert branch.embed_dim == 16


def test_conv_branch_global_output_shape() -> None:
    from toi_triage.models.exonet import ConvBranch
    branch = ConvBranch(in_channels=1, conv_filters=[16, 16, 32])
    x = torch.zeros(4, 1, 201)
    out = branch(x)
    assert out.shape == (4, 32)


def test_conv_branch_local_output_shape() -> None:
    from toi_triage.models.exonet import ConvBranch
    branch = ConvBranch(in_channels=1, conv_filters=[16, 16])
    x = torch.zeros(4, 1, 61)
    out = branch(x)
    assert out.shape == (4, 16)


# --- ExoNetXS forward ---

def test_exonet_forward_lc_only() -> None:
    from toi_triage.models.exonet import ExoNetXS
    model = ExoNetXS()
    g = torch.zeros(2, 201)
    l = torch.zeros(2, 61)
    out = model(g, l)
    assert out.shape == (2, 1)


def test_exonet_forward_with_stellar() -> None:
    from toi_triage.models.exonet import ExoNetXS
    model = ExoNetXS(use_stellar=True, n_stellar_params=4)
    g = torch.zeros(2, 201)
    l = torch.zeros(2, 61)
    s = torch.zeros(2, 4)
    out = model(g, l, stellar=s)
    assert out.shape == (2, 1)


def test_exonet_forward_with_centroid() -> None:
    from toi_triage.models.exonet import ExoNetXS
    model = ExoNetXS(use_centroid=True)
    g = torch.zeros(2, 201)
    l = torch.zeros(2, 61)
    cg = torch.zeros(2, 201)
    cl = torch.zeros(2, 61)
    out = model(g, l, centroid_global=cg, centroid_local=cl)
    assert out.shape == (2, 1)


def test_exonet_training_step_returns_loss() -> None:
    from toi_triage.models.exonet import ExoNetXS
    model = ExoNetXS()
    batch = (
        torch.zeros(4, 201),
        torch.zeros(4, 61),
        torch.zeros(4, 1),
    )
    loss = model.training_step(batch, batch_idx=0)
    assert loss.ndim == 0
    assert loss.item() >= 0.0
