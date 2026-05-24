---
source_file: "src/toi_triage/models/astronet.py"
type: "code"
community: "AstroNet Model"
location: "L1"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/AstroNet_Model
---

# astronet.py

## Connections
- [[TODO apply conv → bn → relu → pool.]] - `rationale_for` [EXTRACTED]
- [[TODO define Conv1d, BatchNorm1d, ReLU, MaxPool1d layers.]] - `rationale_for` [EXTRACTED]
- [[TODO instantiate global branch, local branch, FC head.]] - `rationale_for` [EXTRACTED]
- [[TODO pass through conv blocks, flatten.]] - `rationale_for` [EXTRACTED]
- [[TODO pass views through branches, concat, pass through FC head.]] - `rationale_for` [EXTRACTED]
- [[TODO return Adam with self.lr._1]] - `rationale_for` [EXTRACTED]
- [[TODO stack ConvBlock layers, doubling filters each block.]] - `rationale_for` [EXTRACTED]
- [[TODO unpack batch, forward pass, compute BCE loss, log.]] - `rationale_for` [EXTRACTED]
- [[TODO unpack batch, forward pass, log val_loss and val_auc.]] - `rationale_for` [EXTRACTED]
- [[Astronet]] - `contains` [EXTRACTED]
- [[Astronet baseline dual-branch 1D CNN for planetnot-planet classification.  Arc]] - `rationale_for` [EXTRACTED]
- [[AstronetBranch]] - `contains` [EXTRACTED]
- [[ConvBlock]] - `contains` [EXTRACTED]

#graphify/code #graphify/EXTRACTED #community/AstroNet_Model