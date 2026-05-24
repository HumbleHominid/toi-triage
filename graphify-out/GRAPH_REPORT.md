# Graph Report - toi-triage  (2026-05-24)

## Corpus Check
- 32 files · ~16,316 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 461 nodes · 652 edges · 29 communities (27 shown, 2 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 58 edges (avg confidence: 0.83)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `590f6769`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- [[_COMMUNITY_Model Implementation, Tests & AstroNet-K2|Model Implementation, Tests & AstroNet-K2]]
- [[_COMMUNITY_Preprocessing Code & Tests|Preprocessing Code & Tests]]
- [[_COMMUNITY_Kepler Exoplanet Classifiers — AstroNet & ExoMiner|Kepler Exoplanet Classifiers — AstroNet & ExoMiner]]
- [[_COMMUNITY_Dashboard & Prediction Pipeline|Dashboard & Prediction Pipeline]]
- [[_COMMUNITY_Calibration & Operational Evaluation|Calibration & Operational Evaluation]]
- [[_COMMUNITY_Transit Detection & Kepler Catalog|Transit Detection & Kepler Catalog]]
- [[_COMMUNITY_Ansdell 2018 — Stellar Parameters Extension|Ansdell 2018 — Stellar Parameters Extension]]
- [[_COMMUNITY_Light Curve Data Access|Light Curve Data Access]]
- [[_COMMUNITY_TOIKOI Catalog Access|TOI/KOI Catalog Access]]
- [[_COMMUNITY_Star-Disjoint Dataset Splits|Star-Disjoint Dataset Splits]]
- [[_COMMUNITY_Configuration & Project Docs|Configuration & Project Docs]]
- [[_COMMUNITY_Astronet-Triage-v2 & TESS FFI Pipeline|Astronet-Triage-v2 & TESS FFI Pipeline]]
- [[_COMMUNITY_Dashboard Tests|Dashboard Tests]]
- [[_COMMUNITY_Catalog Tests|Catalog Tests]]
- [[_COMMUNITY_Dataset Split Tests|Dataset Split Tests]]
- [[_COMMUNITY_Operational Evaluation Tests|Operational Evaluation Tests]]
- [[_COMMUNITY_Light Curve Tests|Light Curve Tests]]
- [[_COMMUNITY_Calibration Tests|Calibration Tests]]
- [[_COMMUNITY_Package Init|Package Init]]
- [[_COMMUNITY_Global View Bins Constant|Global View Bins Constant]]
- [[_COMMUNITY_Local View Bins Constant|Local View Bins Constant]]
- [[_COMMUNITY_Community 27|Community 27]]
- [[_COMMUNITY_Community 28|Community 28]]

## God Nodes (most connected - your core abstractions)
1. `Astronet` - 35 edges
2. `AstroNet (Shallue & Vanderburg 2018) — base Kepler exoplanet classifier architecture` - 20 edges
3. `ExoMiner` - 14 edges
4. `MultiModalModel` - 13 edges
5. `Planetary Candidates Observed by Kepler. VII. (Q1-Q17 DR24)` - 11 edges
6. `synthetic_light_curve` - 10 edges
7. `TemperatureScaling` - 10 edges
8. `AstroNet Extended with Stellar Parameters (Ansdell et al. 2018)` - 10 edges
9. `MultiModalModel` - 9 edges
10. `main` - 9 edges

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

## Communities (29 total, 2 thin omitted)

### Community 0 - "Model Implementation, Tests & AstroNet-K2"
Cohesion: 0.06
Nodes (52): Artificial Transit Injection, AUTOVETTER, Data Validation (DV) Pipeline, KOI Dispositions (PC/FP/NTP), NASA Exoplanet Archive, Planetary Candidates Observed by Kepler. VII. (Q1-Q17 DR24), Transiting Planet Search (TPS) Pipeline, AstroNet (Shallue & Vanderburg 2018) — base Kepler exoplanet classifier architecture (+44 more)

### Community 1 - "Preprocessing Code & Tests"
Cohesion: 0.06
Nodes (38): Centroid motion as false-positive indicator, centroid_view, compute_centroid_offsets, synthetic_light_curve, centroid_view(), compute_centroid_offsets(), Centroid offset time series preprocessing.  Centroid motion during transit indic, Return the time series of centroid displacement from its out-of-transit mean. (+30 more)

### Community 2 - "Kepler Exoplanet Classifiers — AstroNet & ExoMiner"
Cohesion: 0.08
Nodes (35): Human Supervision Requirement (AstroNet-K2), K2-293b, K2-294b, K2 Detrending (Everest, K2SFF), Liang Yu (K2-to-TESS Author Bridge), AstroNet-K2 Paper (Dattilo et al. 2019), Star-Disjoint Training Split (K2), Astronet (+27 more)

### Community 3 - "Dashboard & Prediction Pipeline"
Cohesion: 0.07
Nodes (43): load_predictions, load_retrospective, load_toi_catalog, main, panel_ranked_queue, panel_retrospective, panel_tic_lookup, fetch_toi_table (+35 more)

### Community 4 - "Calibration & Operational Evaluation"
Cohesion: 0.09
Nodes (24): Factors Affecting Neural Network Calibration, Expected Calibration Error (ECE), Isotonic Regression Calibration, On Calibration of Modern Neural Networks, Platt Scaling, Calibration Relevance to Exoplanet Triage, reliability_diagram, TemperatureScaling (+16 more)

### Community 5 - "Transit Detection & Kepler Catalog"
Cohesion: 0.08
Nodes (17): MultiModalModel, Multi-modal model: Astronet + stellar parameters + centroid head, late fusion., Small MLP that embeds the stellar parameters vector., # TODO: define Linear → ReLU → Linear layers., # TODO: pass through MLP., Late-fusion multi-modal classifier for exoplanet transit signals.      Inputs:, # TODO: instantiate global branch, local branch, centroid branch, # TODO: encode each stream, concat embeddings, pass through fusion head. (+9 more)

### Community 6 - "Ansdell 2018 — Stellar Parameters Extension"
Cohesion: 0.09
Nodes (20): Ansdell et al. 2018 (arXiv:1810.13434), Armstrong et al. 2021 — Exoplanet Validation with ML (arXiv:2008.10516), Kovacs et al. 2002 — BLS algorithm (arXiv:astro-ph/0206099), Shallue & Vanderburg 2018 (arXiv:1712.05044), Tey et al. 2023 (arXiv:2301.01371), A calibrated triage system for TESS exoplanet candidates, Approach, Deliverables (+12 more)

### Community 7 - "Light Curve Data Access"
Cohesion: 0.12
Nodes (17): preprocess_lc, sigma_clip, spline_detrend, preprocess_lc(), PDCSAP light curve detrending: sigma clipping and spline normalisation., Remove outlier cadences beyond sigma standard deviations from the median.      A, # TODO: iteratively mask cadences where |flux - median| > sigma * std, Fit and divide out a piecewise cubic spline to remove long-term trends.      Pro (+9 more)

### Community 8 - "TOI/KOI Catalog Access"
Cohesion: 0.1
Nodes (20): 12-week timeline: `toi-triage`, Block 1 (Weeks 1–2): Immersion and plumbing, Block 2 (Weeks 3–4): Preprocessing pipeline, Block 3 (Weeks 5–6): Baseline replication, Block 4 (Weeks 7–8): Multi-modal extension, Block 5 (Weeks 9–10): Calibration, cross-mission, dashboard, Block 6 (Weeks 11–12): Polish, automation, writeup, Post-launch: the retrospective compounds (+12 more)

### Community 9 - "Star-Disjoint Dataset Splits"
Cohesion: 0.13
Nodes (17): download_kepler_lc(), download_tess_lc(), lc_to_arrays(), load_cached_lc(), Download and cache Kepler and TESS light curves via lightkurve., Return the PDCSAP light curve for a Kepler target, using disk cache.      Downlo, # TODO: use lk.search_lightcurve + .download_all(), stitch quarters,, Return the PDCSAP light curve for a TESS target, using disk cache.      Args: (+9 more)

### Community 10 - "Configuration & Project Docs"
Cohesion: 0.16
Nodes (18): 98.0% Accuracy, 97.5% Average Precision on DR24 KOI Test Set, AstroNet Extended with Stellar Parameters (Ansdell et al. 2018), Centroid Motion Features (third auxiliary input channel), Data Augmentation to Alleviate Model Over-fitting, Stellar Parameters Constrain Physically Plausible Transit Depths, Dual-Branch CNN (Global + Local View), Scientific Domain Knowledge Improves Exoplanet Transit Classification with Deep Learning, Stellar Parameters Input Vector (Teff, logg, metallicity, radius, mass) (+10 more)

### Community 11 - "Astronet-Triage-v2 & TESS FFI Pipeline"
Cohesion: 0.2
Nodes (14): _assert_disjoint(), Star-disjoint and time-based dataset splits.  IMPORTANT: Never use random row sp, Split a TCE/TOI DataFrame into train/val/test with no shared star IDs.      Assi, # TODO: shuffle unique star IDs with seed, slice into val/test/train, Split a DataFrame chronologically: train < val_cutoff <= val < test_cutoff <= te, # TODO: slice df by time thresholds, then call _assert_disjoint., Raise ValueError if any star ID appears in more than one split.      Args:, # TODO: compute pairwise set intersections; raise with a descriptive (+6 more)

### Community 12 - "Dashboard Tests"
Cohesion: 0.17
Nodes (15): Armstrong et al. 2021 (GPC), AstroNet-Triage, BLS Algorithm (Box Least Squares), Kepler Mission / DR25, Kovacs et al. 2002 (BLS paper), Odd/Even Transit Depth Diagnostic, Physical Transit Shape Model, Planet Recovery Rate Comparison (+7 more)

### Community 13 - "Catalog Tests"
Cohesion: 0.16
Nodes (12): fetch_koi_table, fetch_stellar_parameters, fetch_koi_table(), fetch_stellar_parameters(), fetch_toi_table(), Fetch and cache KOI and TOI catalog tables from NASA Exoplanet Archive., Return the Kepler DR25 cumulative KOI table with dispositions.      Fetches from, # TODO: use astroquery.ipac.nexsci.nasa_exoplanet_archive to fetch (+4 more)

### Community 14 - "Dataset Split Tests"
Cohesion: 0.22
Nodes (4): test_load_predictions_raises_not_implemented, test_load_retrospective_raises_not_implemented, test_load_toi_catalog_raises_not_implemented, Tests for src/dashboard/app.py.

### Community 15 - "Operational Evaluation Tests"
Cohesion: 0.25
Nodes (4): test_fetch_koi_table_raises_not_implemented, test_fetch_stellar_parameters_raises_not_implemented, test_fetch_toi_table_raises_not_implemented, Tests for src/data/catalog.py.

### Community 16 - "Light Curve Tests"
Cohesion: 0.25
Nodes (4): test_assert_disjoint_raises_not_implemented, test_star_disjoint_split_raises_not_implemented, test_time_based_split_raises_not_implemented, Tests for src/data/splits.py.

### Community 17 - "Calibration Tests"
Cohesion: 0.25
Nodes (4): test_rank_unvetted_tois_raises_not_implemented, test_retrospective_table_raises_not_implemented, test_top_n_precision_raises_not_implemented, Tests for src/eval/operational.py.

### Community 18 - "Package Init"
Cohesion: 0.25
Nodes (4): test_ece_raises_not_implemented, test_reliability_diagram_raises_not_implemented, test_temperature_scaling_forward_raises_not_implemented, Tests for src/eval/calibration.py.

### Community 19 - "Global View Bins Constant"
Cohesion: 0.25
Nodes (4): test_download_kepler_lc_raises_not_implemented, test_download_tess_lc_raises_not_implemented, test_lc_to_arrays_raises_not_implemented, Tests for src/data/lightcurves.py.

### Community 20 - "Local View Bins Constant"
Cohesion: 0.29
Nodes (6): CLAUDE.md, Commit Authorship, Core Principles, Documentation Style, graphify, Python Environment

## Knowledge Gaps
- **140 isolated node(s):** `Tests for src/preprocess/detrend.py.`, `Shared pytest fixtures. All fixtures are network-free.`, `Tests for src/data/catalog.py.`, `Tests for src/data/splits.py.`, `Tests for src/eval/operational.py.` (+135 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TemperatureScaling` connect `Calibration & Operational Evaluation` to `Kepler Exoplanet Classifiers — AstroNet & ExoMiner`?**
  _High betweenness centrality (0.211) - this node is a cross-community bridge._
- **Why does `Astronet` connect `Kepler Exoplanet Classifiers — AstroNet & ExoMiner` to `Model Implementation, Tests & AstroNet-K2`, `Dashboard Tests`?**
  _High betweenness centrality (0.209) - this node is a cross-community bridge._
- **Why does `NotImplementedError scaffold pattern` connect `Kepler Exoplanet Classifiers — AstroNet & ExoMiner` to `Light Curve Data Access`?**
  _High betweenness centrality (0.203) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Astronet` (e.g. with `AstronetBranch` and `NotImplementedError scaffold pattern`) actually correct?**
  _`Astronet` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Are the 3 inferred relationships involving `ExoMiner` (e.g. with `Multi-Diagnostic Fusion Architecture` and `Centroid Time Series Sub-Network`) actually correct?**
  _`ExoMiner` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Are the 2 inferred relationships involving `MultiModalModel` (e.g. with `Astronet` and `NotImplementedError scaffold pattern`) actually correct?**
  _`MultiModalModel` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Tests for src/preprocess/detrend.py.`, `Shared pytest fixtures. All fixtures are network-free.`, `Tests for src/data/catalog.py.` to the rest of the system?**
  _140 weakly-connected nodes found - possible documentation gaps or missing edges._