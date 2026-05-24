---
type: community
cohesion: 0.40
members: 5
---

# View Tests

**Cohesion:** 0.40 - moderately connected
**Members:** 5 nodes

## Members
- [[Tests for srcpreprocessviews.py.]] - rationale - tests/test_views.py
- [[test_global_view_raises_not_implemented()]] - code - tests/test_views.py
- [[test_local_view_raises_not_implemented()]] - code - tests/test_views.py
- [[test_phase_fold_raises_not_implemented()]] - code - tests/test_views.py
- [[test_views.py]] - code - tests/test_views.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/View_Tests
SORT file.name ASC
```
