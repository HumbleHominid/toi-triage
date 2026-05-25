"""Training entry point for the ExoNetXS baseline (light-curve-only mode).

Usage:
    python -m toi_triage.train                 # uses configs/ defaults
    python -m toi_triage.train --max-epochs 5  # quick smoke test
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path

import polars as pl
import pytorch_lightning as pl_lightning
from omegaconf import OmegaConf
from pytorch_lightning.callbacks import LearningRateMonitor, ModelCheckpoint
from pytorch_lightning.loggers import TensorBoardLogger
from torch.utils.data import DataLoader

from toi_triage.data.dataset import KeplerTCEDataset
from toi_triage.data.splits import star_disjoint_split
from toi_triage.models.exonet import ExoNetXS

_PROJECT_ROOT = Path(__file__).parents[2]
_CONFIGS = _PROJECT_ROOT / "configs"
_DATA_CFG = OmegaConf.load(_CONFIGS / "data.yaml")
_DEFAULT_PROCESSED = _PROJECT_ROOT / _DATA_CFG.processed_parquet

logger = logging.getLogger(__name__)


def train(max_epochs: int | None = None) -> None:
    """Load processed data, split, and train ExoNetXS baseline."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    train_cfg = OmegaConf.load(_CONFIGS / "train.yaml")
    model_cfg = OmegaConf.load(_CONFIGS / "model.yaml")
    eval_cfg = OmegaConf.load(_CONFIGS / "eval.yaml")

    if not _DEFAULT_PROCESSED.exists():
        raise FileNotFoundError(
            f"Processed dataset not found at {_DEFAULT_PROCESSED}. "
            "Run `make preprocess-kepler` first."
        )

    df = pl.read_parquet(_DEFAULT_PROCESSED)
    logger.info(
        "Loaded %d TCEs (label=1: %d, label=0: %d)",
        df.height,
        df.filter(pl.col("label") == 1).height,
        df.filter(pl.col("label") == 0).height,
    )

    train_df, val_df, test_df = star_disjoint_split(
        df,
        star_id_col="kepid",
        val_frac=eval_cfg.val_frac,
        test_frac=eval_cfg.test_frac,
        seed=eval_cfg.seed,
        label_col="label",
    )
    logger.info(
        "Split sizes — train: %d, val: %d, test: %d",
        train_df.height,
        val_df.height,
        test_df.height,
    )

    train_ds = KeplerTCEDataset(train_df)
    val_ds = KeplerTCEDataset(val_df)

    num_workers = int(train_cfg.num_workers)
    train_dl = DataLoader(
        train_ds,
        batch_size=int(train_cfg.batch_size),
        shuffle=True,
        num_workers=num_workers,
        persistent_workers=num_workers > 0,
    )
    val_dl = DataLoader(
        val_ds,
        batch_size=int(train_cfg.batch_size),
        shuffle=False,
        num_workers=num_workers,
        persistent_workers=num_workers > 0,
    )

    model = ExoNetXS(
        global_length=int(model_cfg.global_length),
        local_length=int(model_cfg.local_length),
        n_stellar_params=int(model_cfg.n_stellar_params),
        kernel_size=int(model_cfg.kernel_size),
        pool_size=int(model_cfg.pool_size),
        fc_hidden=int(model_cfg.fc_hidden),
        dropout=float(model_cfg.dropout),
        use_centroid=bool(model_cfg.use_centroid),
        use_stellar=bool(model_cfg.use_stellar),
        lr=float(train_cfg.lr),
        weight_decay=float(train_cfg.weight_decay),
    )

    tb_logger = TensorBoardLogger(
        save_dir=str(_PROJECT_ROOT / train_cfg.log_dir),
        name="exonet_xs_baseline",
    )
    checkpoint_cb = ModelCheckpoint(
        dirpath=str(_PROJECT_ROOT / train_cfg.checkpoint_dir),
        filename="exonet_xs_baseline-{epoch:02d}-{val_auc:.4f}",
        monitor="val_auc",
        mode="max",
        save_top_k=3,
    )
    lr_monitor = LearningRateMonitor(logging_interval="epoch")

    epochs = max_epochs if max_epochs is not None else int(train_cfg.max_epochs)
    trainer = pl_lightning.Trainer(
        max_epochs=epochs,
        accelerator=str(train_cfg.device),
        precision=int(train_cfg.precision),
        gradient_clip_val=float(train_cfg.gradient_clip_val),
        logger=tb_logger,
        callbacks=[checkpoint_cb, lr_monitor],
        log_every_n_steps=50,
    )

    trainer.fit(model, train_dl, val_dl)
    logger.info("Training complete. Checkpoints: %s", train_cfg.checkpoint_dir)
    logger.info("TensorBoard logs: tensorboard --logdir %s", train_cfg.log_dir)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-epochs", type=int, default=None)
    args = parser.parse_args()
    train(max_epochs=args.max_epochs)
