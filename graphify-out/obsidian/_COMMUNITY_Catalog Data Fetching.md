---
type: community
cohesion: 0.18
members: 11
---

# Catalog Data Fetching

**Cohesion:** 0.18 - loosely connected
**Members:** 11 nodes

## Members
- [[TODO query TIC via astroquery.mast.Catalogs.query_criteria.]] - rationale - src/toi_triage/data/catalog.py
- [[TODO use astroquery to fetch the toi table, write to cache_path.]] - rationale - src/toi_triage/data/catalog.py
- [[TODO use astroquery.ipac.nexsci.nasa_exoplanet_archive to fetch]] - rationale - src/toi_triage/data/catalog.py
- [[Fetch and cache KOI and TOI catalog tables from NASA Exoplanet Archive.]] - rationale - src/toi_triage/data/catalog.py
- [[Return stellar parameters for the given TIC IDs from the TIC catalog.      Args]] - rationale - src/toi_triage/data/catalog.py
- [[Return the Kepler DR25 cumulative KOI table with dispositions.      Fetches from]] - rationale - src/toi_triage/data/catalog.py
- [[Return the current TESS Objects of Interest catalog.      Fetches from NASA Exop]] - rationale - src/toi_triage/data/catalog.py
- [[catalog.py]] - code - src/toi_triage/data/catalog.py
- [[fetch_koi_table()]] - code - src/toi_triage/data/catalog.py
- [[fetch_stellar_parameters()]] - code - src/toi_triage/data/catalog.py
- [[fetch_toi_table()]] - code - src/toi_triage/data/catalog.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Catalog_Data_Fetching
SORT file.name ASC
```
