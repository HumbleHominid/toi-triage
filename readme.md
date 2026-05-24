# toi-triage

> Calibrated planet-probability triage for TESS Objects of Interest.

## Goal

Rank unvetted TESS Objects of Interest (TOIs) by their probability of being real planets, with calibrated uncertainty, to prioritise scarce follow-up telescope time.

## Framing

~7,650 TESS candidates exist as of mid-2025; only ~640 are confirmed. The bottleneck is human vetting time and ground-based follow-up. This system answers *which unvetted candidates deserve telescope time next* — a calibrated-probability problem, not an accuracy problem.

## Approach

Train a multi-modal CNN on Kepler DR25 Threshold Crossing Events (labels are mature and well-curated). Inputs follow the dual-view representation of Shallue & Vanderburg (2018) extended with stellar parameters and centroid offsets (Ansdell et al. 2018). Calibrate output probabilities with temperature scaling (Guo et al. 2017). Run inference on currently unvetted TOIs.

## Pipeline

1. **Catalog fetch** — KOI and TOI tables via NASA Exoplanet Archive (`src/data/catalog.py`)
2. **Light curve download** — PDCSAP light curves with disk caching (`src/data/lightcurves.py`)
3. **Detrending** — 3σ clipping, spline detrending (`src/preprocess/detrend.py`)
4. **View generation** — 201-bin global + 61-bin local phase-folded views (`src/preprocess/views.py`)
5. **Centroid offsets** — centroid time series per Ansdell et al. 2018 (`src/preprocess/centroids.py`)
6. **Star-disjoint splits** — no TIC/KIC ID may appear in more than one split (`src/data/splits.py`)

## Modeling

- **Baseline** — Astronet: two parallel 1D CNN branches (global + local) → concat → dense → sigmoid (`src/models/astronet.py`)
- **Multi-modal** — Astronet + stellar parameters + centroid head, late fusion (`src/models/multimodal.py`)
- **Calibration** — temperature scaling on validation set; ECE + reliability diagrams reported from day one (`src/eval/calibration.py`)

## Evaluation

- **AUC** on Kepler binary task (target ≥ 0.97).
- **ECE + reliability diagrams** — calibration reported alongside discrimination metrics.
- **Cross-mission** — honest evaluation of performance drop when applying Kepler-trained models to TESS.
- **Operational metric** — top-N precision against subsequent TFOPWG dispositions (`src/eval/operational.py`).

## Dashboard

Three-panel Streamlit app (`src/dashboard/app.py`):

1. **TIC ID lookup** — single-candidate view with light curve, phase-folded views, predicted probability + CI.
2. **Ranked queue** — unvetted TOIs sorted by predicted planet probability, filterable by sector/magnitude/radius.
3. **Retrospective** — past predictions vs. subsequent TFOPWG dispositions, auto-updating monthly.

## Limitations

- Cross-mission gap: model trained on Kepler 30-min cadence; TESS cadences differ. Performance drop is expected and quantified.
- Labels are only as good as TFOPWG dispositions, which accumulate slowly.
- Calibration tested on held-out Kepler data; TESS calibration is approximate until sufficient TESS dispositions accumulate.

## References

See `references.md` for full citations. Key papers:

- Shallue & Vanderburg 2018 (arXiv:1712.05044) — Astronet architecture and dual-view representation
- Ansdell et al. 2018 (arXiv:1810.13434) — multi-modal extensions
- Yu et al. 2019 (arXiv:1904.02726) — TESS triage framing
- Tey et al. 2023 (arXiv:2301.01371) — Astronet-Triage-v2
- Guo et al. 2017 (arXiv:1706.04599) — temperature scaling and ECE
