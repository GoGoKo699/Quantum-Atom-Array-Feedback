# A joint measurement attaining the feedback bound

[Model](README.md) · [Converse](converse.md) · [Next: classical reference](assembly.md)

The receiver designer first builds an ensemble of label states. Each member carries a safe action word. The average needs to reproduce the original label state to vanishing trace distance. A purification then turns the ensemble into an optical measurement. This reverses the direction of the lower-bound argument.

## One set, five safe choices

Use the [single-site label state](converse.md) $`\rho`$. In a five-site set retain the no-hole basis vector $`g`$ and the five single-hole vectors $`j`$. Let $`\tau`$ be the normalized projection of $`\rho^{\otimes5}`$ onto this space. Write

```math
Z=(1-\delta)^5+5\delta(1-\delta)^4,\quad
u=(1-\delta)^5/Z,\quad b=\delta(1-\delta)^4/Z.
```

The nonredundant entries of $`\tau`$ are

```math
\tau_{gg}=u,\quad \tau_{gj}=\sqrt{rub},\quad
\tau_{jj}=b,\quad \tau_{jk}=rb\quad(j\ne k).
```

The discarded probability for all sets together is at most $`10N\delta^2=o(1)`$. Projecting a purification and normalizing shows that the trace distance from $`\tau^{\otimes N}`$ to the original label state is at most $`\sqrt{1-Z^N}`$.

For choice $`i`$, set row and column $`i`$ to zero. Multiply the remaining entries as follows.

| Entry | Multiplier | Reason |
|---|---:|---|
| Ground diagonal | 1 | All five choices retain it |
| Ground to hole and its adjoint | 5/4 | Four choices retain each hole |
| Hole diagonal | 5/4 | The same four choices |
| Distinct holes | 5/3 | Three choices retain both labels |

Call this matrix $`\sigma_i`$. Each has trace one, and their uniform average is $`\tau`$. By construction the selected site cannot be empty in $`\sigma_i`$. It remains to check positivity. Divide the Schur complement of the ground diagonal by $`b`$. On the four remaining holes it is

```math
(5/4-5r/3)I+(5r/3-25r/16)\mathbf1\mathbf1^*.
```

Its eigenvalues are $`5/4-5r/3`$ three times and $`5(1-r)/4`$ once. They are nonnegative throughout $`0\lt r\le3/4`$. Positivity still holds at equality, where the transverse eigenvalues vanish exactly.

## Entropy of a safe choice

For both $`\tau`$ and $`\sigma_i`$, the uniform hole vector couples to the ground, while its orthogonal complement is diagonal. In that two-dimensional block the top eigenvalue is $`u+\|z\|^2+O(\delta^2)`$, with $`z`$ the vector of ground-to-hole entries. This follows by solving the quadratic, using $`u=1-O(\delta)`$ and the hole block of size $`O(\delta)`$.

The total mass of all small eigenvalues is therefore $`(5-5r)\delta+O(\delta^2)`$ for $`\tau`$ and $`(5-25r/4)\delta+O(\delta^2)`$ for any $`\sigma_i`$. Each nonzero small eigenvalue is of order $`\delta`$ for a fixed allowed $`r`$. Indeed the transverse eigenvalues are explicit and the smaller eigenvalue in the coupled block is its determinant divided by the top eigenvalue. Hence

```math
N[S(\tau)-S(\sigma_1)]
=\frac{5r}{4}v\log_2(1/\delta)+O(v).
```

## Sampling a short list of plans

An exact uniform average over all $`5^N`$ words is needlessly expensive. The following soft covering argument keeps track of the changing source. Let $`L=\log_2(1/\delta)`$, $`w=v^{3/4}L`$ and draw $`M`$ independent uniform words $`x`$, where

```math
M=\left\lceil 2^{N[S(\tau)-S(\sigma_1)]+3w}\right\rceil.
```

Write $`D_x=\bigotimes_{a=1}^N\sigma_{x_a}`$. Its expectation is $`T=\tau^{\otimes N}`$. Let $`P`$ select eigenvalues of $`T`$ with negative binary logarithm within $`w`$ of $`NS(\tau)`$. Define $`P_x`$ similarly for $`D_x`$, centered at $`NS(\sigma_1)`$. Zero eigenvalues are excluded.

Under each spectrum, sample an eigenvalue with its own probability. Its negative log has variance $`O(\delta L^2)`$ per set, by the small-eigenvalue estimates. The product log is a sum of independent contributions, so Chebyshev bounds each atypical mass by $`O(vL^2/w^2)=o(1)`$. For the second projection onto $`P`$ the expected missed mass on $`D_x`$ equals the missed mass on $`T`$.

Set $`Y_x=P P_x D_x P_x P`$. Then $`\mathbb E\|D_x-Y_x\|_1=o(1)`$. To see this, use the triangle inequality through $`PD_xP`$, contraction under projection and the bound $`\|D-PDP\|_1\le2\sqrt{\mathrm{Tr}[(I-P)D]}`$ for a state $`D`$. The last inequality follows by factoring $`D`$ into square roots and applying Hilbert–Schmidt Cauchy–Schwarz to the two removed terms.

The rank of $`P`$ is at most $`2^{NS(\tau)+w}`$, and $`\|Y_x\|_\infty\le2^{-NS(\sigma_1)+w}`$. For the empirical mean $`\overline Y`$, independence removes the cross terms in the centered second moment. Therefore

```math
\begin{aligned}
\mathbb E\|\overline Y-\mathbb E Y_x\|_1
&\le \sqrt{\frac{\mathrm{rank}(P)}{M}\mathbb E\,\mathrm{Tr}(Y_x^2)}\\
&\le 2^{-w/2}.
\end{aligned}
```

We used $`\mathrm{Tr}(Y_x)\le1`$. Removing the projections in this **estimate** shows there is a fixed list for which the average of the original $`D_x`$ is within $`o(1)`$ in trace norm of $`T`$. Keeping the original states matters because the projections need not preserve the safe-action support.

## From a list to an optical receiver

Purify each original list state $`D_{x(m)}`$ to $`|d_m\rangle`$. The pure state

```math
\frac{1}{\sqrt M}\sum_{m=1}^M|m\rangle|d_m\rangle
```

purifies the list average. Reading $`m`$ selects an occupied site in every set with certainty in this auxiliary experiment. The actual label marginal is within vanishing trace distance of that average by the two preceding approximations.

By Uhlmann's theorem and the fidelity–trace distance inequalities, an isometry on the **optical** part of the actual purification, with ancillas if needed, produces a pure state within vanishing trace distance of this auxiliary one. An explicit choice maximizes the overlap by the polar decomposition of the cross matrix between the two purifications. Measuring the index and sending it to the controller now fails with probability $`o(1)`$ by contractivity. The labels themselves are never accessed. The controller looks up $`x(m)`$ and selects its sites.

Since $`w=o(vL)`$, the required $`\lceil\log_2 M\rceil`$ bits meet the converse. The list and isometry may be expensive to build. This is a communication optimum, with no assertion of polynomial optical or classical complexity.
