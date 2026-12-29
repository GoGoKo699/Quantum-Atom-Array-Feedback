# Perfect images and one final move

[Model](README.md) · [Joint receiver](receiver.md) · [Checks](../verification/README.md)

## A perfect classical image

Suppose the camera knows all vacancy bits. Only the communication to the controller is charged. If one set has one hole, a uniformly chosen action avoids it with probability $`4/5`$. Many guesses can share a short index.

Let $`K`$ be the number of sets containing exactly one vacancy. With probability tending to one no set contains multiple vacancies. Conditional on this event and the affected set indices, each hole position is independent and uniform. A fixed action word then works with probability $`(4/5)^K`$. For $`M`$ words the union bound gives at most $`\min(1,M(4/5)^K)`$. Conversely, for any such pattern a random list of independent uniform words fails to offer a valid choice with probability

```math
[1-(4/5)^K]^M\le \exp[-M(4/5)^K].
```

By averaging one fixed list suffices. Unconditionally $`K`$ is binomial with success parameter $`5\delta(1-\delta)^4`$. Its mean is $`5v+o(1)`$ and variance is asymptotic to $`5v`$. The negligible multiple-vacancy event changes success by $`o(1)`$. At

```math
\log_2 M=\log_2(5/4)(5v+x\sqrt{5v})+o(\sqrt v)
```

the optimal success tends to the standard normal distribution function $`\Phi(x)`$. Indeed, a buffer of $`v^{1/4}`$ around the cutoff $`\log_2 M/\log_2(5/4)`$ makes each exponential bound decisive on its respective side. The central limit theorem assigns vanishing mass to the buffer. Taking the cutoff above the mean by $`v^{3/4}`$ achieves vanishing failure with leading cost $`5v\log_2(5/4)`$.

## A grid where the optical model arises

This example separates the instantaneous selection task from the time spent moving atoms. Take a square array of $`N`$ cells, each a $`3\times3`$ square of traps with one target at its center. The final action can use the center or any axial neighbor. Initially each trap is occupied independently with probability $`2/3`$. A perfect initial occupancy image is available to the planner. The atoms carry no stored quantum data.

Each tick permits disjoint nearest-neighbor swaps of trap contents, including empty traps, followed by independent loss of each remaining atom with probability $`c/N`$, $`c>0`$ fixed. Idle traps suffer the same hazard. There is no reloading. Allow

```math
D=\lceil A\sqrt{\ln N}\rceil
```

initial ticks with sufficiently large fixed $`A`$, followed by the optical image, instantaneous feedback and one final tick. The first schedule depends only on the initial image. There is no motion conditional on unexplored trap contents.

**Position the candidates.** Partition each side into intervals of between $`h`$ and $`2h`$ cells with $`h=\lceil a\sqrt{\ln N}\rceil`$. A rectangular block of $`b`$ cells has expected initial count $`6b`$. The probability of fewer than $`5b`$ is at most $`e^{-b/12}`$ by a multiplicative Chernoff bound. Taking $`a^2>12`$ and a union bound supplies all blocks with enough atoms with probability tending to one.

Ignoring future losses, assign five atoms per cell to the five candidates and extend that assignment to a permutation in the block. Route it in row, column and row phases. For width $`W`$ and height $`H`$ in trap units, each item gives an edge from its original row to its destination row. This bipartite multigraph is $`W`$-regular. Hall's condition follows by counting edges, so repeatedly remove perfect matchings and assign one intermediate column to each matching. Rows can arrange the items into those columns, each column routes them to distinct destination rows, then rows finish. Odd-even transposition sorting on each line takes at most the line length in disjoint swaps. Thus $`2W+H\le18h`$ ticks suffice, padded with idle steps. Choose $`A>18a`$. Blocks run in parallel.

**Apply feedback.** Each assigned candidate follows a disjoint trajectory in space and time. Conditional on a successful initial assignment the candidates therefore have independent vacancies with

```math
\delta=1-(1-c/N)^D,\qquad N\delta\sim cD.
```

This lies in the theorem regime. The image need only interrogate the five candidates per cell. Select a live candidate by the joint receiver and swap that site into its center if needed. Disjoint cells make this a valid single tick. Surviving the last tick has probability $`(1-c/N)^N\to e^{-c}`$ conditional on a correct selection. Every method pays this final hazard. The achieved array yield thus tends to the largest possible value $`e^{-c}`$. Without an updated image, the $`N`$ selected trajectories must survive all $`D+1`$ ticks, giving at most $`(1-c/N)^{N(D+1)}\to0`$.

The feedback bound also applies if the planner leaves some candidate slots unfilled initially. A fully populated candidate experiment can simulate these missing trajectories by replacing their light with vacuum. Any selection that works in the simulated experiment still works with the additional candidates. Independent outside observations cannot reveal candidate deaths. The comparison assumes predetermined permutations and the fixed scan time. Changing those assumptions, adding reservoir refills or permitting another observation changes the control problem.
