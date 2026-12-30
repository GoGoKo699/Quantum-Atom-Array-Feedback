# A single image supplies its own phase reference

[Model](README.md) · [Known-phase receiver](receiver.md) · [Checks](../verification/README.md)

Suppose the array has one common unknown optical phase. There are M=5N modes. Each vacancy sends vacuum, and every occupied site sends a coherent state of amplitude $`\sqrt\mu\,e^{i\phi}`$. The receiver has no external optical reference. It may implement arbitrary measurements commuting with total photon number. The image remains nondestructive, and the list of possible feedback words is fixed in advance.

**Result.** For fixed positive brightness, any known-phase measurement of the image can be simulated with the same message alphabet and vanishing average total variation of the outcome probabilities conditional on the vacancy pattern. The error is uniform in the common phase, even if that phase varies with the pattern. The assumption needed for simulation is $`\mathbb E h^2=o(M)`$ for hole count h.

In the [sparse array model](README.md) this gives the same threshold $`\mu=\ln(4/3)`$ and the same optimal leading bit cost

```math
(5e^{-\mu}/4+o(1))N\delta\log_2(1/\delta)
```

at or above threshold. At equality the coefficient is 15/16. We transfer the whole-array measurement. A receiver restricted to separate five-mode measurements is a different constraint.

## Extracting the collective mode

Apply a fixed passive mode transformation with uniform first row. It preserves total number and factors the conditional coherent state into a bright mode with real amplitude at phase zero

```math
b_h=\sqrt{\mu M}(1-h/M)
```

and a dark coherent vector with mean photon count $`\lambda_h=\mu h(1-h/M)`$. This follows by subtracting the bright energy from the total $`\mu(M-h)`$. Both amplitudes acquire the same phase. Set $`b=\sqrt{\mu M}`$. Replacing the bright mode by the coherent state of amplitude b at the prevailing phase costs at most $`\sqrt{\mu/M}\,h`$ in half trace distance by the coherent-state overlap formula.

This replacement is only for bounding the error. It avoids tuning the measurement to the unknown number of vacancies. We charge it twice, once for the actual signal and once for the known-phase comparison.

## An invariant measurement

Write the known-phase POVM after the mode transformation at phase zero. Compress its effects to the known bright vector of amplitude b to get a dark-mode POVM F. This is a mathematical definition of the effects. No extra photons are supplied.

For each total photon number t use the isometry

```math
V_t:|t-\ell\rangle_{\rm bright}|z\rangle_{\rm dark}
\longmapsto |z\rangle_{\rm dark},\qquad \ell=\sum_i z_i\le t .
```

Here z is a dark occupation vector. Use effects $`V_t^\dagger F_y V_t`$ on that sector and sum the blocks for each message y. Completeness follows from the isometry. The effects commute with total number. They retain off-diagonal terms between dark counts because the bright count changes in compensation. The isometry itself need never be implemented as a particle-removing operation.

To bound the outcome error, take real Poisson amplitudes $`c_j=e^{-b^2/2}b^j/\sqrt{j!}`$ for nonnegative j and zero otherwise. Let $`d_z`$ be the phase-zero dark amplitudes. After the analysis isometries, a purification using a formal total-count register has coefficients $`c_{t-\ell}d_z`$. The sector phase $`e^{it\phi}`$ can be removed in that register. The desired ideal dark state has a purification with coefficients $`c_t d_z`$. Their squared Euclidean distance is

```math
\sum_z|d_z|^2\sum_{t\ge0}(c_{t-\ell}-c_t)^2
\le\frac{\lambda_h+\lambda_h^2}{b^2}.
```

Indeed a one-step shift costs squared norm $`\mathbb E(1-\sqrt J/b)^2`$ for J Poisson of mean $`b^2`$. This is at most $`\mathbb E(1-J/b^2)^2=1/b^2`$. Telescope ℓ unilateral isometric shifts and average the square using the dark Poisson second moment. Partial trace and any POVM give total variation at most the Euclidean distance of the purifications.

## Returning to feedback

Conditionally on a pattern the total variation is thus at most

```math
2h\sqrt{\mu/M}+\sqrt{(\lambda_h+\lambda_h^2)/(\mu M)}.
```

Under independent vacancies, $`\mathbb E h^2/M=\delta(1-\delta)+M\delta^2\to0`$. Cauchy–Schwarz gives the claimed average convergence. Every chosen plan is evaluated against the same true occupancy pattern, so the whole-array failure probability changes by o(1) without a union bound over targets. Neither t nor the dark counts need be transmitted.

The [known-phase lower bounds](converse.md) apply because a receiver with a phase standard can implement every invariant measurement. The [exclusion converse](exclusion.md) covers all fixed brightnesses below threshold, including zero. The matching known-phase list can be simulated exactly in message size, including at equality.

Common phase is essential. Under independent uniform phases at each pixel, both signals are diagonal in photon number. Any joint measurement then reduces to photon counting and classical processing. The fixed-brightness obstruction in the [counting calculation](exclusion.md) applies even with unlimited messages. The present proof also makes no efficiency claim for the large conditional measurements.
