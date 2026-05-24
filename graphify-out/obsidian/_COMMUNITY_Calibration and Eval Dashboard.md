---
type: community
cohesion: 0.12
members: 24
---

# Calibration and Eval Dashboard

**Cohesion:** 0.12 - loosely connected
**Members:** 24 nodes

## Members
- [[Ansdell et al. 2018 (arXiv1810.13434)]] - paper - references.md
- [[Armstrong et al. 2021 — Exoplanet Validation with ML (arXiv2008.10516)]] - paper - references.md
- [[Calibrated probability framing]] - rationale - project_description.md
- [[Coughlin et al. 2016 — Kepler DR24 (arXiv1512.06149)]] - paper - references.md
- [[Guo et al. 2017 (arXiv1706.04599)]] - paper - references.md
- [[Kovacs et al. 2002 — BLS algorithm (arXivastro-ph0206099)]] - paper - references.md
- [[Shallue & Vanderburg 2018 (arXiv1712.05044)]] - paper - references.md
- [[Star-disjoint split constraint]] - rationale - src/toi_triage/data/splits.py
- [[TemperatureScaling_1]] - code - src/toi_triage/eval/calibration.py
- [[Tey et al. 2023 (arXiv2301.01371)]] - paper - references.md
- [[Yu et al. 2019 (arXiv1904.02726)]] - paper - references.md
- [[_assert_disjoint]] - code - src/toi_triage/data/splits.py
- [[eval.yaml]] - document - configs/eval.yaml
- [[expected_calibration_error]] - code - src/toi_triage/eval/calibration.py
- [[model.yaml]] - document - configs/model.yaml
- [[panel_tic_lookup]] - code - src/toi_triage/dashboard/app.py
- [[preprocess.yaml]] - document - configs/preprocess.yaml
- [[project_description]] - document - project_description.md
- [[references]] - document - references.md
- [[reliability_diagram]] - code - src/toi_triage/eval/calibration.py
- [[star_disjoint_split]] - code - src/toi_triage/data/splits.py
- [[time_based_split]] - code - src/toi_triage/data/splits.py
- [[top_n_precision]] - code - src/toi_triage/eval/operational.py
- [[train.yaml]] - document - configs/train.yaml

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Calibration_and_Eval_Dashboard
SORT file.name ASC
```

## Connections to other communities
- 2 edges to [[_COMMUNITY_Dashboard Semantic Layer]]

## Top bridge nodes
- [[Yu et al. 2019 (arXiv1904.02726)]] - degree 5, connects to 1 community
- [[panel_tic_lookup]] - degree 2, connects to 1 community