"""ExoNet-XS: compact dual-branch 1D CNN with optional stellar-params and centroid inputs.

Architecture (Ansdell et al. 2018, arXiv:1810.13434, §3.3 + Fig. 2):
  - Global branch: Conv(16) → Pool → Conv(16) → Pool → Conv(32) → GlobalMaxPool → embed 32
  - Local branch:  Conv(16) → Pool → Conv(16) → GlobalMaxPool → embed 16
  - Optional stellar-params vector concatenated to fusion embedding.
  - Centroid is a second input channel stacked with flux (not a separate branch).
  - FC head: Linear(fusion_dim, 512) → ReLU → Dropout → Linear(512, 1)

Triage mode: use_centroid=False, use_stellar=False (Block 3 baseline).
Full mode:   use_centroid=True, use_stellar=True (Block 4 extension).
"""

from __future__ import annotations

import torch
import torch.nn as nn
import torch.nn.functional as F
import pytorch_lightning as pl
from torchmetrics.classification import BinaryAUROC, BinaryAveragePrecision


class ConvBlock(nn.Module):
    """Conv1d + BatchNorm1d + ReLU, with optional MaxPool1d."""

    def __init__(
        self,
        in_channels: int,
        out_channels: int,
        kernel_size: int,
        pool_size: int = 2,
        pool: bool = True,
    ) -> None:
        super().__init__()
        layers: list[nn.Module] = [
            nn.Conv1d(in_channels, out_channels, kernel_size, padding=kernel_size // 2),
            nn.BatchNorm1d(out_channels),
            nn.ReLU(),
        ]
        if pool:
            layers.append(nn.MaxPool1d(pool_size))
        self.block = nn.Sequential(*layers)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.block(x)


class ConvBranch(nn.Module):
    """Stack of ConvBlocks ending in a global max pool.

    Intermediate blocks use regular MaxPool1d; the final block uses
    AdaptiveMaxPool1d(1) so output length is always 1 regardless of input
    length (embed_dim == conv_filters[-1]).
    """

    def __init__(
        self,
        in_channels: int,
        conv_filters: list[int],
        kernel_size: int = 5,
        pool_size: int = 2,
        dropout: float = 0.0,
    ) -> None:
        super().__init__()
        self.embed_dim: int = conv_filters[-1]

        blocks: list[nn.Module] = []
        prev = in_channels
        for i, out in enumerate(conv_filters):
            is_last = i == len(conv_filters) - 1
            blocks.append(ConvBlock(prev, out, kernel_size, pool_size, pool=not is_last))
            if dropout > 0.0:
                blocks.append(nn.Dropout(dropout))
            prev = out
        self.blocks = nn.Sequential(*blocks)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.blocks(x)
        return F.adaptive_max_pool1d(x, 1).squeeze(-1)


class ExoNetXS(pl.LightningModule):
    """ExoNet-XS classifier for exoplanet transit signals.

    Required inputs:
      - global_view: (B, global_length) phase-folded flux
      - local_view:  (B, local_length)  phase-folded flux (transit window)

    Optional inputs (controlled by use_centroid / use_stellar at init time):
      - centroid_global: (B, global_length) phase-folded centroid offsets
      - centroid_local:  (B, local_length)  phase-folded centroid offsets
      - stellar:         (B, n_stellar_params) normalised stellar parameters

    When use_centroid=True, centroid views are stacked as a second channel with
    the flux views (in_channels becomes 2). When use_stellar=True, the stellar
    vector is concatenated to the fused embedding before the FC head.

    Reference: Ansdell et al. 2018, arXiv:1810.13434, §3.3 and Figure 2.
    """

    def __init__(
        self,
        global_length: int = 201,
        local_length: int = 61,
        n_stellar_params: int = 4,
        kernel_size: int = 5,
        pool_size: int = 2,
        fc_hidden: int = 512,
        dropout: float = 0.5,
        use_centroid: bool = False,
        use_stellar: bool = False,
        lr: float = 1e-4,
        weight_decay: float = 0.0,
    ) -> None:
        super().__init__()
        self.save_hyperparameters()

        in_channels = 2 if use_centroid else 1

        self.global_branch = ConvBranch(
            in_channels, [16, 16, 32], kernel_size, pool_size, dropout
        )
        self.local_branch = ConvBranch(
            in_channels, [16, 16], kernel_size, pool_size, dropout
        )

        fusion_dim = self.global_branch.embed_dim + self.local_branch.embed_dim
        if use_stellar:
            fusion_dim += n_stellar_params

        self.fc_head = nn.Sequential(
            nn.Linear(fusion_dim, fc_hidden),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(fc_hidden, 1),
        )

        self._loss_fn = nn.BCEWithLogitsLoss()
        self._val_auroc = BinaryAUROC()
        self._val_ap = BinaryAveragePrecision()

    def forward(
        self,
        global_view: torch.Tensor,
        local_view: torch.Tensor,
        centroid_global: torch.Tensor | None = None,
        centroid_local: torch.Tensor | None = None,
        stellar: torch.Tensor | None = None,
    ) -> torch.Tensor:
        if self.hparams.use_centroid:
            assert centroid_global is not None and centroid_local is not None
            g_in = torch.stack([global_view, centroid_global], dim=1)
            l_in = torch.stack([local_view, centroid_local], dim=1)
        else:
            g_in = global_view.unsqueeze(1)
            l_in = local_view.unsqueeze(1)

        g_emb = self.global_branch(g_in)
        l_emb = self.local_branch(l_in)
        fusion = torch.cat([g_emb, l_emb], dim=1)

        if self.hparams.use_stellar:
            assert stellar is not None
            fusion = torch.cat([fusion, stellar], dim=1)

        return self.fc_head(fusion)

    def training_step(
        self,
        batch: tuple[torch.Tensor, ...],
        batch_idx: int,
    ) -> torch.Tensor:
        global_view, local_view, label = batch
        logit = self(global_view, local_view)
        loss = self._loss_fn(logit, label)
        self.log("train_loss", loss, on_step=False, on_epoch=True, prog_bar=True)
        return loss

    def validation_step(
        self,
        batch: tuple[torch.Tensor, ...],
        batch_idx: int,
    ) -> None:
        global_view, local_view, label = batch
        logit = self(global_view, local_view)
        loss = self._loss_fn(logit, label)
        prob = torch.sigmoid(logit).squeeze(1)
        lbl = label.squeeze(1).int()
        self._val_auroc.update(prob, lbl)
        self._val_ap.update(prob, lbl)
        self.log("val_loss", loss, on_step=False, on_epoch=True, prog_bar=True)
        self.log("val_auc", self._val_auroc, on_step=False, on_epoch=True, prog_bar=True)
        self.log("val_ap", self._val_ap, on_step=False, on_epoch=True)

    def configure_optimizers(self) -> torch.optim.Optimizer:
        return torch.optim.Adam(
            self.parameters(),
            lr=self.hparams.lr,
            weight_decay=self.hparams.weight_decay,
        )
