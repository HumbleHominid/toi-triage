---
type: community
cohesion: 0.40
members: 5
---

# Catalog Tests

**Cohesion:** 0.40 - moderately connected
**Members:** 5 nodes

## Members
- [[Tests for srcdatacatalog.py.]] - rationale - tests/test_catalog.py
- [[test_catalog.py]] - code - tests/test_catalog.py
- [[test_fetch_koi_table_raises_not_implemented()]] - code - tests/test_catalog.py
- [[test_fetch_stellar_parameters_raises_not_implemented()]] - code - tests/test_catalog.py
- [[test_fetch_toi_table_raises_not_implemented()]] - code - tests/test_catalog.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Catalog_Tests
SORT file.name ASC
```
