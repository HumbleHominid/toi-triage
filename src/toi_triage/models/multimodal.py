"""Multi-modal model: Astronet + stellar parameters + centroid head, late fusion.

Extends the Astronet baseline with two additional input streams:
  1. Stellar parameters vector (Teff, R_star, log_g, Fe_H).
  2. Phase-folded centroid offset time series.

All streams are concatenated before the final classification head (late fusion).

Reference: Ansdell et al. 2018, arXiv:1810.13434, Section 3.
"""

from __future__ import annotations

import torch
import torch.nn as nn
import pytorch_lightning as pl

from toi_triage.models.astronet import AstronetBranch


class StellarParamsHead(nn.Module):
    """Small MLP that embeds the stellar parameters vector."""

    def __init__(
        self,
        n_params: int = 4,
        hidden_units: int = 32,
        out_units: int = 16,
    ) -> None:
        # TODO: define Linear → ReLU → Linear layers.
        super().__init__()
        raise NotImplementedError

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # TODO: pass through MLP.
        raise NotImplementedError


class MultiModalModel(pl.LightningModule):
    """Late-fusion multi-modal classifier for exoplanet transit signals.

    Inputs:
      - global_view: (B, 201) phase-folded flux
      - local_view:  (B, 61)  phase-folded flux (transit window)
      - centroid:    (B, 201) phase-folded centroid offsets
      - stellar:     (B, n_stellar_params) normalised stellar parameters

    Output: scalar logit per sample.

    Reference: Ansdell et al. 2018, arXiv:1810.13434, Figure 1.
    """

    def __init__(
        self,
        global_length: int = 201,
        local_length: int = 61,
        n_stellar_params: int = 4,
        num_conv_blocks: int = 5,
        fc_units: list[int] | None = None,
        dropout: float = 0.5,
        lr: float = 1e-4,
    ) -> None:
        # TODO: instantiate global branch, local branch, centroid branch
        # (AstronetBranch), stellar MLP head, and fusion FC layers.
        super().__init__()
        raise NotImplementedError

    def forward(
        self,
        global_view: torch.Tensor,
        local_view: torch.Tensor,
        centroid: torch.Tensor,
        stellar: torch.Tensor,
    ) -> torch.Tensor:
        # TODO: encode each stream, concat embeddings, pass through fusion head.
        raise NotImplementedError

    def training_step(
        self,
        batch: tuple[torch.Tensor, ...],
        batch_idx: int,
    ) -> torch.Tensor:
        # TODO: unpack (global, local, centroid, stellar, label), forward, BCE loss.
        raise NotImplementedError

    def validation_step(
        self,
        batch: tuple[torch.Tensor, ...],
        batch_idx: int,
    ) -> None:
        # TODO: unpack, forward, log val_loss and val_auc.
        raise NotImplementedError

    def configure_optimizers(self) -> torch.optim.Optimizer:
        # TODO: return Adam with self.lr.
        raise NotImplementedError
