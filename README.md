# Quantum feedback for atom arrays

**Can a camera tell a controller which atoms to use without locating every vacancy?** Give each of $`N`$ target sites its own five candidate traps. A controller must select one occupied trap for every target. One wrong choice spoils the entire array.

With one common optical phase, even if unknown, a joint measurement needs only **$`\ln(4/3)\simeq0.288`$ mean detected photons per occupied trap** to succeed with probability tending to one. At any smaller fixed brightness the success probability tends to zero. Even unlimited feedback cannot save a receiver that measures every pixel separately at fixed brightness.

At this threshold the optimal feedback cost, in bits, is

```math
\left(\frac{15}{16}+o(1)\right) N\delta\log_2(1/\delta).
```

Here the vacancies are independent with probability $`\delta`$, with $`N\delta\to\infty`$ and $`N\delta^2\to0`$. A hole sends vacuum. An occupied trap sends a pure phase-locked coherent state in its own mode. The message selects a complete plan from a prearranged list. Internal processing and storage are unrestricted.

| What the camera receives | How much communication suffices? |
|---|---|
| A perfect classical vacancy image | About $`1.610\,N\delta`$ bits, enough to avoid the holes without sending their addresses |
| Coherent signals at threshold | The logarithm above is unavoidable, even with a joint measurement of the entire image |
| Individually counted photons at threshold | No message size suffices |

**Where does the reference come from?** A [number-conserving receiver](science/shared-phase.md) uses the uniform optical mode as its internal reference. The dark modes retain the vacancy pattern. No additional image or phase message is required. Independent unknown phases at each pixel would remove the advantage.

**Why the extra logarithm?** Purify the image by keeping a quantum register of occupancy labels. Every successful plan forces the selected labels close to a definite value. The remaining labels must still account for the coherence of the original register. That constraint reduces their entropy, and the message must cover the difference. A random list of plans and a single joint measurement attain the bound.

[Theorem and model](science/README.md) · [Photon threshold](science/exclusion.md) · [Bit lower bound](science/converse.md) · [Receiver](science/receiver.md) · [Classical image and assembly](science/assembly.md)

The result concerns selecting live sources **before** motion. An [ideal grid example](science/assembly.md) charges one final movement step and its losses. The optical model assumes a nondestructive, phase-preserving image. It does not specify a fluorescence camera or an efficient optical circuit.

## How quickly does the whole array become reliable?

With unrestricted feedback the brightness transition has width $`1/\sqrt{5N\delta}`$. The same limiting success curve holds with one unknown common optical phase. [Proof and example](science/brightness-window.md)

## Read and reproduce

- Start with the [learning guide](learning/README.md), [30 milestones](learning/MILESTONES.md) or [source bridge](learning/ANCHOR_BRIDGE.md).
- Compare [earlier results](references/RELATED_WORK.md) and their [bibliographic records](references/references.bib). For retrieval, see [llms.txt](llms.txt).
- Run `python3 verification/check.py` with Python 3.10 or later and NumPy. Also run `python3 verification/check_phase.py` for the sector test. The [verification guide](verification/README.md) explains the expected matrix, entropy and loss checks.

## One phase for an entire image

At the known-phase two-bank exclusion boundary, the optimal chance that every cell passes stays bounded away from both zero and one without a phase standard.

The common optical phase forces a single photon total for the entire array, and the uniform modes supply an internal reference. See also [Quantum-Exclusion-Multiplicativity](https://github.com/GoGoKo699/Quantum-Exclusion-Multiplicativity). Exclusion of one pair of letters gives a polygon equality for each cell.

[Result and argument](science/phase-boundary.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
