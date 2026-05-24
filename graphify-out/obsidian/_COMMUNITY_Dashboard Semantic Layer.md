---
type: community
cohesion: 0.18
members: 15
---

# Dashboard Semantic Layer

**Cohesion:** 0.18 - loosely connected
**Members:** 15 nodes

## Members
- [[Cross-mission domain gap]] - rationale - project_description.md
- [[data.yaml]] - document - configs/data.yaml
- [[download_kepler_lc]] - code - src/toi_triage/data/lightcurves.py
- [[download_tess_lc]] - code - src/toi_triage/data/lightcurves.py
- [[environment.yml]] - document - environment.yml
- [[fetch_koi_table]] - code - src/toi_triage/data/catalog.py
- [[fetch_toi_table]] - code - src/toi_triage/data/catalog.py
- [[load_predictions]] - code - src/toi_triage/dashboard/app.py
- [[load_retrospective]] - code - src/toi_triage/dashboard/app.py
- [[load_toi_catalog]] - code - src/toi_triage/dashboard/app.py
- [[main]] - code - src/toi_triage/dashboard/app.py
- [[panel_ranked_queue]] - code - src/toi_triage/dashboard/app.py
- [[panel_retrospective]] - code - src/toi_triage/dashboard/app.py
- [[rank_unvetted_tois]] - code - src/toi_triage/eval/operational.py
- [[retrospective_table]] - code - src/toi_triage/eval/operational.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Dashboard_Semantic_Layer
SORT file.name ASC
```

## Connections to other communities
- 2 edges to [[_COMMUNITY_Calibration and Eval Dashboard]]

## Top bridge nodes
- [[main]] - degree 7, connects to 1 community
- [[retrospective_table]] - degree 3, connects to 1 community