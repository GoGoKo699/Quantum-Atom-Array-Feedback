# How quickly does the whole array become reliable?

Use [five candidate traps per target](README.md) and a single nondestructive image. A vacancy sends vacuum and an occupied pixel sends a coherent state of brightness $`\mu`$. Allow the controller to receive any of the $`5^N`$ possible plans. Success means that **every** selected trap is occupied.

Write $`r=e^{-\mu}`$. Suppose $`h`$ distinct cells each contain one vacancy, all other cells are full and the receiver knows the number $`h`$ alone. The locations may be adversarial. With a known optical phase the best worst-case success is exactly

```math
(1-e(r))^h,\qquad
e(r)=\frac{\big[\sqrt{1+4r}-4\sqrt{1-r}\big]_+^2}{25}.
```

Here $`[z]_+=\max(z,0)`$. When $`h\to\infty`$, $`h=o(N)`$ and $`\sqrt h(r-3/4)\to x`$, optimal success tends to

```math
\exp\big(-[x]_+^2\big)
```

even with only number-conserving measurements and any one common phase. For independent vacancies of probability $`\delta`$ in the original regime $`N\delta\to\infty`$, $`N\delta^2\to0`$, replace $`h`$ in this scaling by $`5N\delta`$. In the independent model even the total count is unknown.

## Local error and the array

The [circulant exclusion criterion](https://arxiv.org/abs/2311.17047) and [minimum-error exclusion for symmetric pure signals](https://arxiv.org/abs/2503.02568) apply to the one-hole problem. Here is a direct verification to fix the coefficient. Use the canonical signal columns $`\psi_i=\sqrt G\,e_i`$ with Gram matrix $`G=(1-r)I+r\mathbf1\mathbf1^*`$ and coordinate vectors $`e_i`$. Put $`b=\mathbf1/\sqrt5`$, $`P=I-bb^*`$ and $`v_i=P e_i`$. Then

```math
\psi_i=\sqrt{(1+4r)/5}\,b+\sqrt{1-r}\,v_i.
```

For any POVM $`E_i`$ the error under a uniform vacancy is one fifth the squared norm of the stacked vector with entries $`\sqrt{E_i}\psi_i`$. The first contribution has norm $`\sqrt{(1+4r)/5}`$ by completeness. The second has squared norm at most

```math
(1-r)\sum_i\mathrm{Tr}(E_i v_i v_i^*)
\le (1-r)\tfrac45\mathrm{Tr}(P)=16(1-r)/5.
```

The reverse triangle inequality proves the lower bound $`e(r)`$. For $`r\ge3/4`$ measure in the reflected basis $`\{(2bb^*-I)e_i\}`$. The diagonal overlaps are $`(\sqrt{1+4r}-4\sqrt{1-r})/5`$. Below threshold in $`r`$ the [zero-error construction](exclusion.md) applies. Symmetry gives the same error at each site. Extend the measurement on unused subspaces arbitrarily since a full cell always passes.

Product measurements reach the asserted success for every placement. For an upper bound even give away which cells have vacancies and draw the vacancy positions independently and uniformly there. A single cell has reward operators $`R_i=\sum_{j\ne i}|\psi_j\rangle\langle\psi_j|/5`$. The dual minimizes $`\mathrm{Tr}\,Y`$ with $`Y\ge R_i`$. Strict feasibility on the finite signal span gives value $`1-e(r)`$. Tensor the positive dual solution to dominate all product rewards for the complete plan. The worst case cannot exceed this average optimum. The bracket before taking the positive part has derivative $`5`$ at $`3/4`$, giving $`h e(r)\to[x]_+^2`$ and the stated limit.

## Center the reference on the dark count

In the [collective-mode receiver](shared-phase.md) let $`M=5N`$. The bright amplitude at phase zero is $`b_h=\sqrt{\mu M}(1-h/M)`$. The dark count $`\ell`$ is Poisson of mean $`\lambda=\mu h(1-h/M)`$. With $`h`$ known, compress the known-phase POVM to this exact bright vector. The resulting dark POVM $`F`$ can be used in each total-number sector $`t`$ through the isometry $`V_t:|t-\ell,z\rangle\mapsto|z\rangle`$ for dark occupation strings $`z`$ of total $`\ell\le t`$. Summing the sector effects $`V_t^*F_i V_t`$ gives a phase-invariant measurement.

Write $`c_j`$ for the square roots of Poisson probabilities of mean $`b_h^2`$, with zero extension to negative indices, and $`d_z`$ for the phase-zero dark amplitudes. The analyzed state has purification coefficients $`c_{t-\ell}d_z`$ after removing the sector phase. For the ideal dark vector use coefficients $`c_{t-m}d_z`$, where $`m`$ is the nearest integer to $`\lambda`$. This shift is free in the comparison register. A unit shift of $`c`$ has squared distance $`\mathbb E(1-\sqrt J/b_h)^2\le1/b_h^2`$ for $`J\sim\mathrm{Pois}(b_h^2)`$, using $`|1-\sqrt y|\le|1-y|`$. Telescoping between the shifts gives squared purification distance at most

```math
\mathbb E(\ell-m)^2/b_h^2\le(\lambda+1)/b_h^2=o(1).
```

The resulting total variation error tends to zero uniformly over placements. Centering removes the squared mean term, allowing, for instance, $`h=\lfloor N^{3/4}\rfloor`$. A known-phase receiver can always emulate the invariant one, proving both directions.

## Unknown count and a numerical scale

With independent vacancies the probability of any multiply vacant cell is at most $`10N\delta^2=o(1)`$, and $`h/(5N\delta)\to1`$ in probability. Conditional on no such cell and on the affected set, positions are independent uniform. The upper bound follows by conditioning. The same known-phase product measurement works for every count. For unknown phase use the [uncentered transfer](shared-phase.md), valid uniformly for brightness near $`\ln(4/3)`$ since $`\mathbb E h^2/(5N)=o(1)`$. Its outcome error is for the entire plan.

For example $`\mu=\ln(4/3)-1/\sqrt{5N\delta}`$ gives $`x=3/4`$, hence limiting success $`e^{-9/16}\simeq0.570`$. This curve concerns unrestricted messages. It leaves the minimum feedback for a prescribed intermediate success open. The [two-bank phase boundary](phase-boundary.md) involves a different ensemble with a phase constraint shared by all cells.

## Reproduce the finite check

From the repository root use Python 3.10 or newer. Run the [standard-library calculation](../verification/check_brightness_window.py) with `python3 verification/check_brightness_window.py`. Its final line ends in `OK`. The finite example tests the reflected basis and the two shift bounds. It does not simulate the complete invariant measurement.

[Learning route](../learning/README.md) · [Project overview](../README.md)
