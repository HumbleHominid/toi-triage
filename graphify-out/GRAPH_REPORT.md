# Graph Report - toi-triage  (2026-05-26)

## Corpus Check
- 34 files · ~19,542 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 656 nodes · 914 edges · 36 communities (34 shown, 2 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 89 edges (avg confidence: 0.82)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `13a09b01`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- [[_COMMUNITY_AstroNet-K2 and TESS Adaptation|AstroNet-K2 and TESS Adaptation]]
- [[_COMMUNITY_Conda Environment Dependencies|Conda Environment Dependencies]]
- [[_COMMUNITY_Kepler Vetting and KOI Catalog|Kepler Vetting and KOI Catalog]]
- [[_COMMUNITY_Dashboard App (Streamlit)|Dashboard App (Streamlit)]]
- [[_COMMUNITY_Phase-Folded View Generation|Phase-Folded View Generation]]
- [[_COMMUNITY_Detrending Pipeline|Detrending Pipeline]]
- [[_COMMUNITY_Model Calibration|Model Calibration]]
- [[_COMMUNITY_Config and Key Papers|Config and Key Papers]]
- [[_COMMUNITY_Light Curve Download and Cache|Light Curve Download and Cache]]
- [[_COMMUNITY_Project Timeline|Project Timeline]]
- [[_COMMUNITY_AstroNet Model Architecture|AstroNet Model Architecture]]
- [[_COMMUNITY_Centroid Preprocessing|Centroid Preprocessing]]
- [[_COMMUNITY_Catalog and Stellar Params Fetch|Catalog and Stellar Params Fetch]]
- [[_COMMUNITY_Star-Disjoint Data Splits|Star-Disjoint Data Splits]]
- [[_COMMUNITY_Algorithm and Mission References|Algorithm and Mission References]]
- [[_COMMUNITY_Lightcurves Tests|Lightcurves Tests]]
- [[_COMMUNITY_Catalog Tests|Catalog Tests]]
- [[_COMMUNITY_Splits Tests|Splits Tests]]
- [[_COMMUNITY_Operational Eval Tests|Operational Eval Tests]]
- [[_COMMUNITY_Calibration Tests|Calibration Tests]]
- [[_COMMUNITY_CLAUDE.md Project Config|CLAUDE.md Project Config]]
- [[_COMMUNITY_Init Modules|Init Modules]]
- [[_COMMUNITY_Init Modules|Init Modules]]
- [[_COMMUNITY_Init Modules|Init Modules]]
- [[_COMMUNITY_Init Modules|Init Modules]]
- [[_COMMUNITY_Init Modules|Init Modules]]
- [[_COMMUNITY_Init Modules|Init Modules]]
- [[_COMMUNITY_Community 34|Community 34]]
- [[_COMMUNITY_Community 35|Community 35]]

## God Nodes (most connected - your core abstractions)
1. `Astronet` - 35 edges
2. `toi-triage conda environment` - 21 edges
3. `AstroNet (Shallue & Vanderburg 2018) — base Kepler exoplanet classifier architecture` - 20 edges
4. `ExoNetXS` - 14 edges
5. `ExoMiner` - 14 edges
6. `MultiModalModel` - 13 edges
7. `KeplerTCEDataset` - 12 edges
8. `Planetary Candidates Observed by Kepler. VII. (Q1-Q17 DR24)` - 11 edges
9. `build_processed_dataset()` - 10 edges
10. `ConvBranch` - 10 edges

## Surprising Connections (you probably didn't know these)
- `top_n_precision` --semantically_similar_to--> `Expected Calibration Error (ECE)`  [INFERRED] [semantically similar]
  src/toi_triage/eval/operational.py → raw/arxiv_1706_04599.md
- `Astronet` ----> `Artificial Transit Injection`  [EXTRACTED]
  src/toi_triage/models/astronet.py → raw/arxiv_1512_06149.md
- `Astronet` ----> `K2 Mission`  [EXTRACTED]
  src/toi_triage/models/astronet.py → raw/arxiv_1903_10507.md
- `Astronet` ----> `AstroNet Cross-Mission Adaptation Lineage`  [EXTRACTED]
  src/toi_triage/models/astronet.py → raw/arxiv_1903_10507.md
- `top_n_precision` --rationale_for--> `Calibrated probability framing`  [INFERRED]
  src/toi_triage/eval/operational.py → project_description.md

## Communities (36 total, 2 thin omitted)

### Community 0 - "AstroNet-K2 and TESS Adaptation"
Cohesion: 0.05
Nodes (52): Human Supervision Requirement (AstroNet-K2), K2-293b, K2-294b, K2 Detrending (Everest, K2SFF), Liang Yu (K2-to-TESS Author Bridge), AstroNet-K2 Paper (Dattilo et al. 2019), Star-Disjoint Training Split (K2), Astronet (+44 more)

### Community 1 - "Conda Environment Dependencies"
Cohesion: 0.05
Nodes (67): Artificial Transit Injection, AUTOVETTER, Data Validation (DV) Pipeline, KOI Dispositions (PC/FP/NTP), NASA Exoplanet Archive, Planetary Candidates Observed by Kepler. VII. (Q1-Q17 DR24), Transiting Planet Search (TPS) Pipeline, AstroNet (Shallue & Vanderburg 2018) — base Kepler exoplanet classifier architecture (+59 more)

### Community 2 - "Kepler Vetting and KOI Catalog"
Cohesion: 0.05
Nodes (53): altair 6.1.0, astropy 7.2.0, astroquery 0.4.11, hydra-core 1.3.2, jupyter 1.1.1, lightkurve 2.6.0, Apple Silicon MPS support rationale, mypy 1.20.2 (+45 more)

### Community 3 - "Dashboard App (Streamlit)"
Cohesion: 0.06
Nodes (32): ConvBlock, ConvBranch, ExoNetXS, ExoNet-XS: compact dual-branch 1D CNN with optional stellar-params and centroid, # TODO: unpack (global, local, centroid_or_None, stellar_or_None, label),, # TODO: unpack batch, forward, log val_loss and val_auc., # TODO: return Adam with self.lr., Single conv1d + batch norm + ReLU + max pool block. (+24 more)

### Community 4 - "Phase-Folded View Generation"
Cohesion: 0.07
Nodes (39): load_predictions, load_retrospective, load_toi_catalog, main, panel_ranked_queue, panel_retrospective, panel_tic_lookup, load_predictions() (+31 more)

### Community 5 - "Detrending Pipeline"
Cohesion: 0.06
Nodes (38): download_kepler_lc(), download_tess_lc(), lc_to_arrays(), load_cached_lc(), Download and cache Kepler and TESS light curves via lightkurve., Return the PDCSAP light curve for a Kepler target, using disk cache.      Downlo, Return the PDCSAP light curve for a Kepler target, using disk cache.      Downlo, Return the PDCSAP light curve for a Kepler target, using disk cache.      Downlo (+30 more)

### Community 6 - "Model Calibration"
Cohesion: 0.08
Nodes (23): preprocess_lc, sigma_clip, spline_detrend, preprocess_lc(), PDCSAP light curve detrending: sigma clipping and spline normalisation., Remove outlier cadences beyond sigma standard deviations from the median.      A, Remove upward outlier cadences beyond sigma standard deviations from the median., # TODO: iteratively mask cadences where |flux - median| > sigma * std (+15 more)

### Community 7 - "Config and Key Papers"
Cohesion: 0.09
Nodes (24): Factors Affecting Neural Network Calibration, Expected Calibration Error (ECE), Isotonic Regression Calibration, On Calibration of Modern Neural Networks, Platt Scaling, Calibration Relevance to Exoplanet Triage, reliability_diagram, TemperatureScaling (+16 more)

### Community 8 - "Light Curve Download and Cache"
Cohesion: 0.09
Nodes (21): Ansdell et al. 2018 (arXiv:1810.13434), Armstrong et al. 2021 — Exoplanet Validation with ML (arXiv:2008.10516), Kovacs et al. 2002 — BLS algorithm (arXiv:astro-ph/0206099), Shallue & Vanderburg 2018 (arXiv:1712.05044), Tey et al. 2023 (arXiv:2301.01371), Yu et al. 2019 (arXiv:1904.02726), A calibrated triage system for TESS exoplanet candidates, Approach (+13 more)

### Community 9 - "Project Timeline"
Cohesion: 0.09
Nodes (21): 12-week timeline: `toi-triage`, Block 1 (Weeks 1–2): Immersion and plumbing, Block 2 (Weeks 3–4): Preprocessing pipeline, Block 3 (Weeks 5–6): Baseline replication, Block 4 (Weeks 7–8): Multi-modal extension, Block 5 (Weeks 9–10): Calibration, cross-mission, dashboard, Block 6 (Weeks 11–12): Polish, automation, writeup, Post-launch: the retrospective compounds (+13 more)

### Community 10 - "AstroNet Model Architecture"
Cohesion: 0.12
Nodes (19): fetch_koi_table, fetch_stellar_parameters, fetch_toi_table, fetch_koi_table(), fetch_stellar_parameters(), fetch_toi_table(), Fetch and cache KOI and TOI catalog tables from NASA Exoplanet Archive., Return the Kepler DR25 cumulative KOI table with dispositions.      Fetches from (+11 more)

### Community 11 - "Centroid Preprocessing"
Cohesion: 0.15
Nodes (14): KeplerTCEDataset, PyTorch Dataset for preprocessed Kepler TCE views., Dataset of phase-folded global + local views for Kepler DR25 TCEs.      Expects, Dataset, _make_df(), Tests for src/data/dataset.py., test_dataset_item_dtypes(), test_dataset_item_shapes() (+6 more)

### Community 12 - "Catalog and Stellar Params Fetch"
Cohesion: 0.17
Nodes (17): _assert_disjoint(), Star-disjoint and time-based dataset splits.  IMPORTANT: Never use random row sp, Raise ValueError if any star ID appears in more than one split.      Args:, Split a TCE/TOI DataFrame into train/val/test with no shared star IDs.      Assi, Split a TCE/TOI DataFrame into train/val/test with no shared star IDs.      Assi, # TODO: shuffle unique star IDs with seed, slice into val/test/train, Split a DataFrame chronologically: train < val_cutoff <= val < test_cutoff <= te, # TODO: slice df by time thresholds, then call _assert_disjoint. (+9 more)

### Community 13 - "Star-Disjoint Data Splits"
Cohesion: 0.16
Nodes (18): 98.0% Accuracy, 97.5% Average Precision on DR24 KOI Test Set, AstroNet Extended with Stellar Parameters (Ansdell et al. 2018), Centroid Motion Features (third auxiliary input channel), Data Augmentation to Alleviate Model Over-fitting, Stellar Parameters Constrain Physically Plausible Transit Depths, Dual-Branch CNN (Global + Local View), Scientific Domain Knowledge Improves Exoplanet Transit Classification with Deep Learning, Stellar Parameters Input Vector (Teff, logg, metallicity, radius, mass) (+10 more)

### Community 14 - "Algorithm and Mission References"
Cohesion: 0.15
Nodes (13): Centroid motion as false-positive indicator, centroid_view, compute_centroid_offsets, centroid_view(), compute_centroid_offsets(), Centroid offset time series preprocessing.  Centroid motion during transit indic, Return the time series of centroid displacement from its out-of-transit mean., # TODO: compute mean centroid position using out-of-transit cadences, (+5 more)

### Community 15 - "Lightcurves Tests"
Cohesion: 0.17
Nodes (10): test_assert_disjoint_raises_not_implemented, test_star_disjoint_split_raises_not_implemented, test_time_based_split_raises_not_implemented, _make_df(), Tests for src/data/splits.py., Build a small synthetic TCE DataFrame with star_id and time columns., test_star_disjoint_split_no_leakage(), test_star_disjoint_split_partitions() (+2 more)

### Community 17 - "Catalog Tests"
Cohesion: 0.25
Nodes (10): synthetic_light_curve, test_global_view_raises_not_implemented, test_local_view_raises_not_implemented, test_phase_fold_raises_not_implemented, Shared pytest fixtures. All fixtures are network-free., Return a tiny synthetic PDCSAP light curve suitable for unit tests.      Generat, synthetic_light_curve(), global_view (+2 more)

### Community 18 - "Splits Tests"
Cohesion: 0.25
Nodes (10): fetch_kic_observations(), fetch_llc_products(), generate_curl_scripts(), main(), Build a MAST product manifest and generate restartable curl scripts for 17k Kepl, Move downloaded _llc.fits files from staging into per-KIC lightkurve cache dirs., Query MAST for Kepler timeseries observations in chunks of KIC IDs., Retrieve product lists in small chunks, filter to _llc.fits, deduplicate. (+2 more)

### Community 19 - "Operational Eval Tests"
Cohesion: 0.2
Nodes (4): test_download_kepler_lc_raises_not_implemented, test_download_tess_lc_raises_not_implemented, test_lc_to_arrays_raises_not_implemented, Tests for src/data/lightcurves.py.

### Community 20 - "Calibration Tests"
Cohesion: 0.22
Nodes (4): test_fetch_koi_table_raises_not_implemented, test_fetch_stellar_parameters_raises_not_implemented, test_fetch_toi_table_raises_not_implemented, Tests for src/data/catalog.py.

### Community 21 - "CLAUDE.md Project Config"
Cohesion: 0.22
Nodes (4): test_load_predictions_raises_not_implemented, test_load_retrospective_raises_not_implemented, test_load_toi_catalog_raises_not_implemented, Tests for src/dashboard/app.py.

### Community 22 - "Init Modules"
Cohesion: 0.22
Nodes (8): Phase-folded light curve view generation.  Implements the dual-view representati, # TODO: compute phase_min/max from duration/period, call phase_fold,, # TODO: compute phase_min/max from duration/period, call phase_fold,, # TODO: compute phase = ((time - t0) / period) mod 1, shift to [-0.5, 0.5],, # TODO: use np.digitize to assign cadences to bins, compute median per bin,, # TODO: use np.digitize to assign cadences to bins, compute median per bin,, # TODO: call phase_fold, then bin_phase_curve with n_bins=GLOBAL_BINS., # TODO: call phase_fold, then bin_phase_curve with n_bins=GLOBAL_BINS.

### Community 23 - "Init Modules"
Cohesion: 0.25
Nodes (4): test_rank_unvetted_tois_raises_not_implemented, test_retrospective_table_raises_not_implemented, test_top_n_precision_raises_not_implemented, Tests for src/eval/operational.py.

### Community 24 - "Init Modules"
Cohesion: 0.25
Nodes (4): test_ece_raises_not_implemented, test_reliability_diagram_raises_not_implemented, test_temperature_scaling_forward_raises_not_implemented, Tests for src/eval/calibration.py.

### Community 25 - "Init Modules"
Cohesion: 0.25
Nodes (8): bin_phase_curve(), global_view(), Median-bin a phase-sorted light curve into n_bins equal-width bins.      Empty b, Median-bin a phase-sorted light curve into n_bins equal-width bins.      Empty b, Return the 201-bin global phase-folded view.      Reference: Shallue & Vanderbur, Return the 201-bin global phase-folded view.      Reference: Shallue & Vanderbur, Return the 201-bin global phase-folded view.      Reference: Shallue & Vanderbur, bin_phase_curve

### Community 26 - "Init Modules"
Cohesion: 0.25
Nodes (7): CLAUDE.md, Commit Authorship, Core Principles, Documentation Style, Environments, graphify, Python Environment

### Community 27 - "Init Modules"
Cohesion: 0.33
Nodes (6): local_view(), phase_fold(), Return the 61-bin local phase-folded view centred on the transit.      The local, Fold a light curve to phase coordinates in [-0.5, 0.5].      Args:         time:, Return the 61-bin local phase-folded view centred on the transit.      The local, Return the 61-bin local phase-folded view centred on the transit.      The local

## Knowledge Gaps
- **232 isolated node(s):** `Tests for src/preprocess/detrend.py.`, `Shared pytest fixtures. All fixtures are network-free.`, `Tests for src/data/catalog.py.`, `Tests for src/data/splits.py.`, `Build a small synthetic TCE DataFrame with star_id and time columns.` (+227 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `star_disjoint_split` connect `Catalog and Stellar Params Fetch` to `Light Curve Download and Cache`, `Config and Key Papers`?**
  _High betweenness centrality (0.157) - this node is a cross-community bridge._
- **Why does `NotImplementedError scaffold pattern` connect `AstroNet-K2 and TESS Adaptation` to `Model Calibration`?**
  _High betweenness centrality (0.155) - this node is a cross-community bridge._
- **Why does `Astronet` connect `AstroNet-K2 and TESS Adaptation` to `Conda Environment Dependencies`?**
  _High betweenness centrality (0.142) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Astronet` (e.g. with `AstronetBranch` and `NotImplementedError scaffold pattern`) actually correct?**
  _`Astronet` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Are the 6 inferred relationships involving `ExoNetXS` (e.g. with `test_exonet_xs_raises_not_implemented()` and `test_exonet_forward_lc_only()`) actually correct?**
  _`ExoNetXS` has 6 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Tests for src/preprocess/detrend.py.`, `Shared pytest fixtures. All fixtures are network-free.`, `Tests for src/data/catalog.py.` to the rest of the system?**
  _232 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `AstroNet-K2 and TESS Adaptation` be split into smaller, more focused modules?**
  _Cohesion score 0.05 - nodes in this community are weakly interconnected._