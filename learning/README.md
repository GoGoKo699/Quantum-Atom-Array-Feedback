# Reading the camera as a controller

[Home](../README.md) · [Map of 30 milestones](MILESTONES.md) · [Textbook bridge](ANCHOR_BRIDGE.md)

Suppose the only empty trap is north of the center. Any of four answers works. A detector can therefore be right about the action while remaining uncertain about the image. The puzzle is how many different action plans the controller needs when the array is large.

1. Start with [the model](../science/README.md). For a concrete scale take $`N=10^6`$ and $`\delta=10^{-4}`$. The expected number of holes is 500, while the expected number of crosses with two or more is at most 0.1. This is the useful separation of scales.
2. Read [the exclusion argument](../science/exclusion.md). Only the **other four** labels survive after a specific choice. That count will appear again in the entropy bound.
3. Use the [bridge to John Watrous](ANCHOR_BRIDGE.md) to turn measurement outcomes into states of an auxiliary register. Then follow the [converse](../science/converse.md) and [construction](../science/receiver.md) together.
4. In [the shared-phase proof](../science/shared-phase.md), compare the detector's shift of the bright photon count to its natural fluctuation.
5. Finish with the [classical image and final motion](../science/assembly.md). Compare the costs of obtaining a usable plan, sending the plan and carrying it out.

The [milestones](MILESTONES.md) trace those steps in detail. The [verification guide](../verification/README.md) offers a shorter numerical route through the critical matrices.

## One phase for an entire image

Use [John Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), §§2.3 and 3.1.2 alongside the existing milestones. Collect the uniform mode of each bank. Compare estimating its phase with projecting onto the total photon number of the complete image. Why would resolving every cell separately lose information?

[Work through the argument](../science/phase-boundary.md).

## How quickly does the whole array become reliable?

At a known vacancy count of order the three-quarter power of the array size, compare the mean and standard deviation of the dark photon number. Which one sets the distance after recentering the comparison register?

[Work through the argument](../science/brightness-window.md) · [Check a finite case](../verification/check_brightness_window.py)
