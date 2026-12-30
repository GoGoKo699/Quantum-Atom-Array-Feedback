# From vacancy identification to safe actions

[Theorem](../science/README.md) · [BibTeX](references.bib)

## The experimental question

[Tian et al.](https://arxiv.org/abs/2209.08038) and [Zhang et al.](https://arxiv.org/abs/2604.08669) study parallel assembly, including the cost of transport planning. [Seubert et al.](https://arxiv.org/abs/2612.38054) demonstrate fast readout and subsequent atom rearrangement with a scanning cavity detector. [Yokoyama et al.](https://arxiv.org/abs/2605.24175) reduce heating by coherent excitation during atom imaging. In an operating code, [Wang et al.](https://arxiv.org/abs/2604.14269) use earlier syndrome observations to detect and replenish lost qubits.

Our question concerns the information in **one fresh image** before a final local move. The signal model specifies the collected state, including a stable phase. Coherent excitation of an atom alone does not imply that its entire detected field is a pure coherent state. The [grid model](../science/assembly.md) also assumes ideal nearest-neighbor permutations and instantaneous control. It gives a mathematical example of the loss regime and does not predict the performance of these experiments.

## Which ingredients carry over?

- [Johnston, Russo and Sikora](https://arxiv.org/abs/2311.17047), Theorem 5.1, give the exact eigenvalue test for exclusion of a circulant ensemble. The five-state brightness threshold is a direct specialization. Our [local calculation](../science/exclusion.md) makes the positivity constraint explicit and extends the comparison to the probability of a correct array with fully pixel-separable effects.
- [Manna and Das Bhowmik](https://arxiv.org/abs/2602.15452) study nonlocality of state exclusion for product states under local operations and classical communication. Their obstruction explains why a single pixel cannot generally certify a choice. We need a positive error floor even on the closed separable cone and a product upper bound uniform in the number of sets.
- [Winter and Massar](https://arxiv.org/abs/quant-ph/0012128) study the information retained when measurement operations are compressed. [Datta, Hsieh, Wilde and Winter](https://arxiv.org/abs/1210.6962), Theorem 3, characterize quantum-to-classical rate distortion for a memoryless source with an average distortion criterion. Here an arbitrary fixed plan already has mean error per site tending to zero. The demand that every choice work simultaneously, along a sequence of changing sources, requires additional estimates.
- [Shen, Gao and Cheng](https://arxiv.org/abs/2202.11590) develop quantum soft covering, in which the empirical mixture of a sampled list approximates a target state. The [receiver](../science/receiver.md) uses this principle. We give the needed estimate directly because the information variance depends on the vacancy density.

The new calculation links a requirement on a physical action to a forced redistribution of coherence in the label register. The [entropy cost](../science/converse.md) and a matching supported ensemble give an exact leading coefficient. The mechanism also explains why one cannot substitute the cost of describing a classical avoidance plan.

The [educational bridge](../learning/ANCHOR_BRIDGE.md) identifies the standard purification, information and measurement tools. These comparisons concern the stated model and do not claim exhaustive bibliographic priority.

## Optical phase

[Bartlett, Rudolph and Spekkens, §§II.B and IV.A](https://arxiv.org/abs/quant-ph/0610030) explain number sectors and relational phase. [Barnett and Croke](https://arxiv.org/abs/0810.1970) review optical state discrimination. The [invariant receiver](../science/shared-phase.md) supplies a quantitative transfer for the complete vacancy-dependent message distribution. The essential estimates use the small second moment of the hole count relative to image size. No claim is made that a cavity or fluorescence readout automatically realizes this signal model.
