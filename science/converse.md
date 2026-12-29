# The coherence that every message must preserve

[Model](README.md) · [Threshold](exclusion.md) · [Next: attaining the rate](receiver.md)

Choosing one occupied site per set fixes one fifth of the vacancy labels. The other four fifths must carry nearly all the initial coherence. The cost of concentrating that coherence gives the feedback bound.

## Introduce labels without giving the receiver access

For one trap consider a pure state of a label register and the received mode,

```math
|\Psi\rangle=\sqrt{1-\delta}\,|0\rangle|\alpha\rangle
  +\sqrt{\delta}\,|1\rangle|0\rangle .
```

Measuring the first register in its displayed basis gives exactly the physical mixture and its vacancy flag. This operation commutes with every optical measurement, so we may defer it. The label marginal before observing any message is

```math
\rho=\begin{pmatrix}
1-\delta & \sqrt{r\delta(1-\delta)}\\
\sqrt{r\delta(1-\delta)} & \delta
\end{pmatrix}.
```

For $`5N`$ sites let $`p_m,\sigma_m`$ be the outcome probabilities and conditional label states. A trace-preserving operation on the light leaves the unconditional labels unchanged. Thus

```math
\sum_m p_m\sigma_m=\rho^{\otimes5N},\qquad
B\ge H(M)\ge 5N S(\rho)-\sum_m p_m S(\sigma_m).
```

The second inequality is the entropy of mixing bound. All entropies use bits. We will bound the conditional term even when the label states are entangled.

## A bound that uses whole-array error

For message $`m`$, write $`A_m`$ for its $`N`$ selected sites. For each site $`j`$ let $`p_{mj}`$ be its conditional vacancy probability and $`a_{mj}`$ the upper off-diagonal entry of the label marginal. Let $`H`$ count all holes after reading the labels. Unconditionally it is binomial with parameters $`5N,\delta`$, even though it may correlate with the message.

If $`F`$ denotes a bad selection anywhere, the number of selected holes is at most $`H\mathbf1_F`$. Cauchy–Schwarz gives

```math
\mathbb E_m \sum_{j\in A_m}p_{mj}
\le \sqrt{(25v^2+5v)\Pr(F)}=o(v).
```

Bounding this number by $`N\Pr(F)`$ would require a much stronger accuracy assumption. Here $`v=N\delta\to\infty`$ and any vanishing failure probability suffices.

Positivity gives $`|a_{mj}|^2\le p_{mj}`$. Applying Cauchy–Schwarz over selected indices and outcomes shows that their total expected absolute coherence is $`o(\sqrt{Nv})`$. The unconditional sum of off-diagonals is $`5N\sqrt{r\delta(1-\delta)}`$. On the remaining $`4N`$ sites, another application gives

```math
\begin{aligned}
\mathbb E_m\sum_{j\notin A_m}|a_{mj}|^2
&\ge \frac{1}{4N}
\left|\mathbb E_m\sum_{j\notin A_m}a_{mj}\right|^2\\
&\ge (25r/4-o(1))v.
\end{aligned}
```

## Convert coherence to bits

For a binary label with lower diagonal entry $`p`$ and off-diagonal $`a`$, its smaller eigenvalue satisfies

```math
\lambda=p(1-p)-|a|^2+\lambda^2
\le p-|a|^2
```

by the determinant identity and $`\lambda\le p`$. Let $`h_2`$ denote binary entropy. Subadditivity bounds each conditional entropy by the sum of $`h_2(\lambda_{mj})`$. The averaged sum of these small eigenvalues is at most $`(5-25r/4+o(1))v`$. Jensen's inequality over messages and sites, followed by the expansion of binary entropy near zero, yields

```math
\mathbb E_m S(\sigma_m)
\le (5-25r/4+o(1))v\log_2(1/\delta).
```

Here we use monotonicity only at the small **averaged** eigenvalue. No individual posterior is assumed small. The prior has smaller eigenvalue $`(1-r)\delta+O(\delta^2)`$, so

```math
5NS(\rho)=(5-5r+o(1))v\log_2(1/\delta).
```

Subtracting gives $`B\ge(5r/4-o(1))v\log_2(1/\delta)`$. A classical vacancy image lacks this off-diagonal constraint. That is why [ordinary covering](assembly.md) has a different cost.
