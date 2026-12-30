# Thirty milestones for quantum feedback

[Study guide](README.md) · [Watrous bridge](ANCHOR_BRIDGE.md) · [Theorem](../science/README.md)

The first eleven milestones establish the physical task and the measurement, entropy and purification tools. The last nineteen connect a local exclusion test to the global communication cost and the survival of an assembled array. The “Depends on” column lists earlier milestones. Each row pairs a section of [Watrous](ANCHOR_BRIDGE.md) with the proof or example it supports.

## Background and preliminaries

| ID | Central question | Understanding target and connection | Depends on | Read |
|---|---|---|---|---|
| M01 | What is the output? | Distinguish naming a usable source from reconstructing a vacancy map. A single vacancy leaves four acceptable actions. | — | &sect;2.3 · [Model](../science/README.md) |
| M02 | What counts as success? | A vanishing fraction of bad choices can still spoil every array. Compare mean distortion with a complete-word test. | M01 | &sect;5.3 · [Model](../science/README.md) |
| M03 | Why a sparse sequence? | Use the expected counts of holes and of pairs in a set to see why one-hole decisions dominate. | M02 | &sect;5.1 · [Model](../science/README.md) |
| M04 | What information enters a pixel? | Separate detected energy, optical amplitude and phase. The vacuum overlap is the square root of the zero-count probability. | M01 | &sect;2.1 · [Model](../science/README.md) |
| M05 | Why is finite-dimensional reasoning exact? | Restrict to the span of the two optical signals, keeping their inner product unchanged. | M04 | &sect;2.1.2 · [Model](../science/README.md) |
| M06 | What do positive effects buy? | A zero probability forces annihilation of the corresponding ket. This turns exclusion into matrix support. | M05 | &sect;2.3 · [Exclusion](../science/exclusion.md) |
| M07 | Why introduce a second register? | Derive a source mixture by tracing out a label and interpret the other reduction as a coherence record. | M04, M05 | &sect;2.1.3 · [Converse](../science/converse.md) |
| M08 | What does a message count? | Bound the entropy of an index by the logarithm of its list size, regardless of internal optical ancillas. | M01, M07 | &sect;5.1.1 · [Converse](../science/converse.md) |
| M09 | Which correlations cost bits? | Read the difference between prior and mean conditional entropy as the Holevo information of a label ensemble. | M07, M08 | &sect;5.3.3 · [Converse](../science/converse.md) |
| M10 | How do small eigenvalues contribute? | Expand binary entropy near zero, recognizing the source of the logarithm in the feedback cost. | M09 | &sect;5.2.1 · [Converse](../science/converse.md) |
| M11 | When are two purifications interchangeable? | Connect high overlap after an isometry with control of the probability of every later test. | M05, M07 | &sect;3.2.2 · [Receiver](../science/receiver.md) |

## Narrative and innovation

| ID | Central question | Understanding target and connection | Depends on | Read |
|---|---|---|---|---|
| M12 | What sets the brightness threshold? | Build the five-state Gram matrix and use the four-dimensional surviving block to test perfect exclusion. | M03, M04, M06 | &sect;3.1.2 · [Exclusion](../science/exclusion.md) |
| M13 | How does one bad set affect the entire array? | Form positive reward operators and tensor the dual bound. This prevents joint decoding from bypassing a local error floor. | M02, M12 | &sect;3.1.2 · [Exclusion](../science/exclusion.md) |
| M14 | Why do individual detectors fail? | Apply the vacuum-to-bright matrix element to separable product terms and derive the contradiction with completeness. | M06, M12 | &sect;6.1.1 · [Exclusion](../science/exclusion.md) |
| M15 | Can classical adaptation across sets help? | Use product-vector expectations in the separable dual to extend the obstruction to the full detector. | M13, M14 | &sect;6.1.1 · [Exclusion](../science/exclusion.md) |
| M16 | What does photon counting lose? | Condition on all modes being dark and recover the exact single-set error. Relate it to the array limit. | M03, M15 | &sect;2.3 · [Exclusion](../science/exclusion.md) |
| M17 | How many holes can a successful message select? | Bound the expected number through the second moment of the total hole count. No convergence speed for failure is assumed. | M02, M03, M07 | &sect;5.1 · [Converse](../science/converse.md) |
| M18 | Where does label coherence go? | Use positivity on selected sites to show that almost all off-diagonal weight remains on the others. | M07, M17 | &sect;2.1.3 · [Converse](../science/converse.md) |
| M19 | Why does concentration have a cost? | Apply Cauchy–Schwarz to four available slots per set and compare the squared amplitude with five unrestricted slots. | M18 | &sect;1.1 · [Converse](../science/converse.md) |
| M20 | How is the bit coefficient forced? | Combine the local determinant, entropy subadditivity and Jensen to extract the exact lower coefficient. | M09, M10, M19 | &sect;5.2.2 · [Converse](../science/converse.md) |
| M21 | Can multiple holes be omitted? | Project a purification onto the good sector and bound the global trace error, keeping the no-hole amplitudes. | M03, M11 | &sect;3.2.2 · [Receiver](../science/receiver.md) |
| M22 | Which ensemble reconstructs the source? | Count how many choices retain each matrix entry. The distinct-hole factor differs from the diagonal one. | M12, M21 | &sect;2.3.3 · [Receiver](../science/receiver.md) |
| M23 | Why does the ensemble remain positive at threshold? | Separate the uniform hole vector and transverse eigenspace. The latter loses rank at equality. | M12, M22 | &sect;1.1.3 · [Receiver](../science/receiver.md) |
| M24 | Does the entropy loss match? | Evaluate the leading small spectrum of each safe matrix and compare with the marginal. | M10, M20, M23 | &sect;5.2.1 · [Receiver](../science/receiver.md) |
| M25 | How short can the action list be? | Choose a sampling exponent equal to the total entropy difference plus slack smaller than the leading cost. | M08, M24 | &sect;5.3.2 · [Receiver](../science/receiver.md) |
| M26 | Why do typical projectors still work? | Track information variance as the source changes. Compare its standard deviation with the slack. | M10, M25 | &sect;5.3.2 · [Receiver](../science/receiver.md) |
| M27 | How does random sampling control trace distance? | Combine a rank bound with a second moment and remove projections before using the support condition. | M11, M26 | &sect;1.1.3 · [Receiver](../science/receiver.md) |
| M28 | Which physical operation sends the message? | Realize an approximate purification by a joint optical isometry and read the word index. Explain why a uniform mode replaces a phase standard without giving access to the labels. | M11, M20, M27 | &sect;3.2.2 · [Receiver](../science/receiver.md) · [Common phase](../science/shared-phase.md) |
| M29 | What if the camera knows every vacancy? | Compare random classical avoidance plans with the coherent receiver and locate the Gaussian fluctuation window. | M03, M08, M28 | &sect;5.1 · [Assembly](../science/assembly.md) |
| M30 | What yield survives motion? | Combine the grid preparation, single image, feedback cost and final loss. Identify why the result requires a nondestructive, phase-stable signal. | M13, M15, M28, M29 | &sect;2.3 · [Assembly](../science/assembly.md) |
