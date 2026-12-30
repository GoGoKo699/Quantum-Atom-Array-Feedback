# Choosing an occupied trap for every target

[Overview](../README.md) · [Learning route](../learning/README.md) · [Prior work](../references/RELATED_WORK.md)

Imagine a target at the center of a cross. It can keep its atom or take one from any of its four neighbors. The camera needs to certify one usable source. If a cross contains a single hole, ruling out that hole as the source is easier than naming it. The distinction persists across an array.

## Model

Take $`N`$ disjoint sets of five traps. Each trap is independently vacant with probability $`\delta=\delta_N`$. Assume

```math
v=N\delta\longrightarrow\infty,\qquad N\delta^2\longrightarrow0.
```

The expected number of holes is $`5v`$. Yet the probability that any set contains two or more is at most $`10N\delta^2`$. The choice $`\delta=N^{-2/3}`$ illustrates both limits.

Each site emits one mode at the receiver. Vacuum $`|0\rangle`$ denotes a vacancy, and the known coherent state $`|\alpha\rangle`$ denotes occupation. The modes form a product conditional on the occupancy pattern. Put

```math
\mu=|\alpha|^2,\qquad
r=|\langle0|\alpha\rangle|^2=e^{-\mu}.
```

The baseline assumes a phase reference. The [common-phase extension](shared-phase.md) removes it. The brightness $`\mu`$ is the mean at the detector for an occupied site. The average total signal is $`5N(1-\delta)\mu`$ photons. Image formation does not change the labels. The two-dimensional span of the possible states per site suffices for all measurement arguments when $`\mu>0`$.

The camera performs any joint measurement on the modes, with arbitrary local ancillas, and sends a single classical message to the controller. With at most $`2^B`$ messages the controller chooses a word in $`\{1,\ldots,5\}^N`$, naming one site in each set. They may agree in advance on a list of words. They have no entanglement between them, extra defect data or second image. Classical coins independent of the pattern can be fixed to a favorable seed. Thus a measurement with a deterministic word per outcome suffices. A run succeeds if every selected site is occupied. No run is discarded.

## Theorem

Fix the brightness as $`N`$ grows.

1. The optimal success probability with unrestricted messages tends to one for $`\mu\ge\ln(4/3)`$ and to zero below this value. A separate joint measurement of each five-mode set suffices for the positive result. Every measurement with fully separable effects across individual modes has success tending to zero at every fixed finite brightness.
2. For $`0\lt r\le3/4`$, any protocol with success tending to one satisfies

```math
\liminf_{N\to\infty}\frac{B}{v\log_2(1/\delta)}
\ \ge\ \frac{5r}{4}.
```

There exists a sequence with success tending to one and ratio converging to $`5r/4`$. It may measure all sets together. The lower bound concerns sequences attaining vanishing failure. It does not assert a sharp transition for each fixed nonzero error.

3. If the image instead gives the vacancy bits perfectly to the camera, the optimal leading communication cost is $`5\log_2(5/4)v`$. Taking $`r=0`$ in part 2 would erase its leading scale. No uniform claim is made for brightness changing with array size.

## Proof route

| Question | Step |
|---|---|
| Can a five-mode observation avoid a hole with certainty? | [The optical threshold](exclusion.md) evaluates the local Gram matrix, then controls joint and pixel-separable measurements on all sets. |
| What must the message reveal? | [Coherence and entropy](converse.md) lower bounds the message using the entropy deficit in a purification. |
| Can one measurement attain that rate? | [A covering construction](receiver.md) decomposes the label state and samples a list of words. |
| Which costs are specific to a quantum image? | [Classical reference and assembly](assembly.md) compares perfectly known labels and separates selection from transport. |

With a single unknown common phase, the [invariant receiver](shared-phase.md) retains the threshold and leading communication law using unrestricted joint processing. The positive result here does not require the invariant receiver to factor across sets.

The assumptions exclude incoherent fluorescence, independent phase fluctuations, image-induced loss, imperfectly resolved modes and constraints on receiver complexity. Those effects can change the experiment. The purpose of five candidates is to model a single nearest-neighbor restoration step, with nonoverlapping choices across the array.
