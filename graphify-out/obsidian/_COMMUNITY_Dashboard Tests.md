---
type: community
cohesion: 0.33
members: 6
---

# Dashboard Tests

**Cohesion:** 0.33 - loosely connected
**Members:** 6 nodes

## Members
- [[Tests for srcdashboardapp.py.]] - rationale - tests/test_app.py
- [[test_app.py]] - code - tests/test_app.py
- [[test_dashboard_import()]] - code - tests/test_app.py
- [[test_load_predictions_raises_not_implemented()]] - code - tests/test_app.py
- [[test_load_retrospective_raises_not_implemented()]] - code - tests/test_app.py
- [[test_load_toi_catalog_raises_not_implemented()]] - code - tests/test_app.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Dashboard_Tests
SORT file.name ASC
```
