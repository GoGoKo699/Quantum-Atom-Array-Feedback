# The optical threshold

[Model](README.md) · [Next: feedback converse](converse.md) · [Credits](../references/RELATED_WORK.md)

## A single hole

Condition on precisely one vacancy. Each of its five possible locations is equally likely. Write $`|\psi_j\rangle`$ for the five-mode signal with vacuum at position $`j`$ and bright light elsewhere. Two different signals disagree at two pixels, giving overlap $`r=e^{-\mu}`$. Their Gram matrix is

```math
G=(1-r)I+r\mathbf1\mathbf1^*.
```

The receiver can select site $`i`$ with zero risk exactly when outcome $`i`$ never occurs on $`|\psi_i\rangle`$, simultaneously for all outcomes. This is state exclusion. The circulant criterion of [Johnston, Russo and Sikora](../references/RELATED_WORK.md) gives $`\sqrt{1+4r}\le4\sqrt{1-r}`$. Here is a direct derivation that will also supply a matrix used in the receiver.

Let $`V`$ have columns $`|\psi_j\rangle`$. For a measurement $`(E_i)`$, the positive matrices $`G_i=V^*E_i V`$ sum to $`G`$. Exclusion means the $`i`$-th diagonal of $`G_i`$ vanishes. Positivity then makes its entire row and column vanish. Conversely, such a decomposition defines a measurement on the column space by conjugating with the inverse of $`V`$ there. For $`r\lt1`$ the columns are linearly independent. At $`r=1`$ the signals agree and exclusion is impossible.

Average a decomposition over simultaneous permutations of sites and outcomes. In $`G_i`$ the four surviving diagonal entries must equal $`1/4`$, since each diagonal is present four times. The distinct surviving off-diagonal entries equal $`r/3`$, since each pair survives three times. Positivity on vectors with zero sum requires $`1/4-r/3\ge0`$. The remaining eigenvalue on the four sites is $`1/4+r`$. This proves necessity and sufficiency of $`r\le3/4`$.

Measuring each set this way protects the whole array except possibly when some set has multiple holes. That event has probability at most $`10N\delta^2`$. With no holes in a set, every outcome works, so the measurement can be extended arbitrarily outside the single-hole span.

## Why processing the whole image cannot lower the brightness

For a five-bit pattern $`z`$ with one indicating vacancy, let $`\rho_z`$ be its optical state. For each decision define its positive reward operator

```math
R_i=\sum_{z:\ z_i=0}\Pr(z)\rho_z.
```

The best single-set success is $`p_*=\max\sum_i\mathrm{Tr}(E_iR_i)`$ over measurements. The dual minimizes $`\mathrm{Tr}\,Y`$ subject to $`Y\ge R_i`$ for every $`i`$. Both programs are strictly feasible by taking uniform effects and a sufficiently large scalar dual. For a complete word the reward factors by independence. Tensoring the dual feasible operator gives a valid bound since $`Y`$ and the rewards are positive. Product measurements attain it. The best probability of getting **every** choice right is therefore $`p_*^N`$.

For $`r>3/4`$ the optimal single-hole error $`e_r`$ is strictly positive by compactness in the finite signal span and the Gram calculation. Thus

```math
p_*^N\le [1-5\delta(1-\delta)^4 e_r]^N
\longrightarrow 0.
```

## The limit of separate detectors

A fully separable measurement has effects that are sums of positive products across individual pixel modes. This includes all adaptive sequences of individual measurements with classical communication. Compression to each two-dimensional span preserves this property.

Suppose such an effect $`E_i`$ never chooses the empty site $`i`$. Every positive product term has zero expectation on $`|\psi_i\rangle`$. One of its factors must therefore kill vacuum at $`i`$ or kill the bright ket at some other site. In both cases

```math
\langle 0|^{\otimes5}E_i|\alpha\rangle^{\otimes5}=0.
```

If this held for all five effects, completeness would imply $`r^{5/2}=0`$, impossible at finite brightness. The compact separable measurement set therefore has a positive single-hole error.

The product bound still holds for this larger comparison across all $`5N`$ pixels. In the separable dual, $`Y-R_i`$ must have nonnegative expectation on each product vector. Consequently the expectation of $`Y`$ on each such vector dominates the corresponding nonnegative reward. Multiplying these scalar inequalities proves feasibility of $`Y^{\otimes N}`$ for the full separable dual. Strong duality holds in finite dimension. For instance the uniform effects are interior because one can take positive local matrices spanning the Hermitian space in opposite perturbation pairs around identity. Their tensor products span the global Hermitian space and have strictly positive coefficients in a decomposition of the identity. This also explains why positivity of $`Y`$ on entangled vectors is unnecessary here.

As a check, ideal photon counting at each pixel can always take a click if there is one. With all five dark, symmetry makes every choice equivalent. The single-set failure probability is exactly

```math
\delta[\delta+(1-\delta)r]^4.
```

The four other sites must be dark when the selected site is empty. Even at the joint threshold, this error remains of order $`\delta`$, too large for the entire array.
