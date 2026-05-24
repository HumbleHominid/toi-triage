---
type: community
cohesion: 0.50
members: 4
---

# Centroid Tests

**Cohesion:** 0.50 - moderately connected
**Members:** 4 nodes

## Members
- [[Tests for srcpreprocesscentroids.py.]] - rationale - tests/test_centroids.py
- [[test_centroid_view_raises_not_implemented()]] - code - tests/test_centroids.py
- [[test_centroids.py]] - code - tests/test_centroids.py
- [[test_compute_centroid_offsets_raises_not_implemented()]] - code - tests/test_centroids.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Centroid_Tests
SORT file.name ASC
```
