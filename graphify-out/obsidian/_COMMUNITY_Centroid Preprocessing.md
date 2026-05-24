---
type: community
cohesion: 0.26
members: 13
---

# Centroid Preprocessing

**Cohesion:** 0.26 - loosely connected
**Members:** 13 nodes

## Members
- [[Centroid motion as false-positive indicator]] - rationale - src/toi_triage/preprocess/centroids.py
- [[bin_phase_curve]] - code - src/toi_triage/preprocess/views.py
- [[centroid_view]] - code - src/toi_triage/preprocess/centroids.py
- [[compute_centroid_offsets]] - code - src/toi_triage/preprocess/centroids.py
- [[global_view]] - code - src/toi_triage/preprocess/views.py
- [[local_view]] - code - src/toi_triage/preprocess/views.py
- [[phase_fold]] - code - src/toi_triage/preprocess/views.py
- [[synthetic_light_curve]] - code - tests/conftest.py
- [[test_centroid_view_raises_not_implemented]] - code - tests/test_centroids.py
- [[test_compute_centroid_offsets_raises_not_implemented]] - code - tests/test_centroids.py
- [[test_global_view_raises_not_implemented]] - code - tests/test_views.py
- [[test_local_view_raises_not_implemented]] - code - tests/test_views.py
- [[test_phase_fold_raises_not_implemented]] - code - tests/test_views.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Centroid_Preprocessing
SORT file.name ASC
```

## Connections to other communities
- 3 edges to [[_COMMUNITY_Baseline Model Components]]

## Top bridge nodes
- [[synthetic_light_curve]] - degree 8, connects to 1 community