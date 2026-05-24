---
type: community
cohesion: 0.14
members: 14
---

# Light Curve Loading

**Cohesion:** 0.14 - loosely connected
**Members:** 14 nodes

## Members
- [[TODO detect file format and deserialise accordingly.]] - rationale - src/toi_triage/data/lightcurves.py
- [[TODO remove NaN rows, normalise flux to median=1.]] - rationale - src/toi_triage/data/lightcurves.py
- [[TODO use lk.search_lightcurve + .download_all(), stitch quarters,]] - rationale - src/toi_triage/data/lightcurves.py
- [[TODO use lk.search_lightcurve(mission=TESS) + .download_all(),]] - rationale - src/toi_triage/data/lightcurves.py
- [[Download and cache Kepler and TESS light curves via lightkurve.]] - rationale - src/toi_triage/data/lightcurves.py
- [[Extract time and flux arrays from a LightCurve, dropping NaN cadences.      Args]] - rationale - src/toi_triage/data/lightcurves.py
- [[Load a previously cached light curve from disk.      Args         cache_path P]] - rationale - src/toi_triage/data/lightcurves.py
- [[Return the PDCSAP light curve for a Kepler target, using disk cache.      Downlo]] - rationale - src/toi_triage/data/lightcurves.py
- [[Return the PDCSAP light curve for a TESS target, using disk cache.      Args]] - rationale - src/toi_triage/data/lightcurves.py
- [[download_kepler_lc()]] - code - src/toi_triage/data/lightcurves.py
- [[download_tess_lc()]] - code - src/toi_triage/data/lightcurves.py
- [[lc_to_arrays()]] - code - src/toi_triage/data/lightcurves.py
- [[lightcurves.py]] - code - src/toi_triage/data/lightcurves.py
- [[load_cached_lc()]] - code - src/toi_triage/data/lightcurves.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Light_Curve_Loading
SORT file.name ASC
```
