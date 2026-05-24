---
type: community
cohesion: 0.07
members: 31
---

# AstroNet Model

**Cohesion:** 0.07 - loosely connected
**Members:** 31 nodes

## Members
- [[TODO apply conv → bn → relu → pool.]] - rationale - src/toi_triage/models/astronet.py
- [[TODO define Conv1d, BatchNorm1d, ReLU, MaxPool1d layers.]] - rationale - src/toi_triage/models/astronet.py
- [[TODO instantiate global branch, local branch, FC head.]] - rationale - src/toi_triage/models/astronet.py
- [[TODO pass through conv blocks, flatten.]] - rationale - src/toi_triage/models/astronet.py
- [[TODO pass views through branches, concat, pass through FC head.]] - rationale - src/toi_triage/models/astronet.py
- [[TODO return Adam with self.lr._1]] - rationale - src/toi_triage/models/astronet.py
- [[TODO stack ConvBlock layers, doubling filters each block.]] - rationale - src/toi_triage/models/astronet.py
- [[TODO unpack batch, forward pass, compute BCE loss, log.]] - rationale - src/toi_triage/models/astronet.py
- [[TODO unpack batch, forward pass, log val_loss and val_auc.]] - rationale - src/toi_triage/models/astronet.py
- [[.__init__()_4]] - code - src/toi_triage/models/astronet.py
- [[.__init__()_3]] - code - src/toi_triage/models/astronet.py
- [[.__init__()_2]] - code - src/toi_triage/models/astronet.py
- [[.configure_optimizers()_1]] - code - src/toi_triage/models/astronet.py
- [[.forward()_4]] - code - src/toi_triage/models/astronet.py
- [[.forward()_3]] - code - src/toi_triage/models/astronet.py
- [[.forward()_2]] - code - src/toi_triage/models/astronet.py
- [[.training_step()_1]] - code - src/toi_triage/models/astronet.py
- [[.validation_step()_1]] - code - src/toi_triage/models/astronet.py
- [[Astronet]] - code - src/toi_triage/models/astronet.py
- [[Astronet baseline dual-branch 1D CNN for planetnot-planet classification.  Arc]] - rationale - src/toi_triage/models/astronet.py
- [[AstronetBranch]] - code - src/toi_triage/models/astronet.py
- [[ConvBlock]] - code - src/toi_triage/models/astronet.py
- [[Dual-branch Astronet classifier.      Inputs global view (201 bins) and local v]] - rationale - src/toi_triage/models/astronet.py
- [[One CNN branch (global or local) consuming a single phase-folded view.]] - rationale - src/toi_triage/models/astronet.py
- [[Single conv1d + batch norm + ReLU + max pool block.]] - rationale - src/toi_triage/models/astronet.py
- [[Tests for srcmodelsastronet.py.]] - rationale - tests/test_astronet.py
- [[astronet.py]] - code - src/toi_triage/models/astronet.py
- [[test_astronet.py]] - code - tests/test_astronet.py
- [[test_astronet_import()]] - code - tests/test_astronet.py
- [[test_astronet_raises_not_implemented()]] - code - tests/test_astronet.py
- [[test_conv_block_raises_not_implemented()]] - code - tests/test_astronet.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/AstroNet_Model
SORT file.name ASC
```

## Connections to other communities
- 2 edges to [[_COMMUNITY_Multimodal Model]]

## Top bridge nodes
- [[AstronetBranch]] - degree 6, connects to 1 community