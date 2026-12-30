# Reproducing the finite checks

[Overview](../README.md) · [Proof map](../science/README.md) · [Check source](check.py)

From the repository root, with Python 3.10 or later and NumPy installed, run

```sh
python3 verification/check.py
```

The following output was obtained with Python 3.12 and NumPy 2.3.5. Rounding in the last printed digit may vary.

```text
Positivity and support passed, conditional rank at threshold = 2
r=0.25   small-spectrum slope=0.312499
r=0.50   small-spectrum slope=0.624998
r=0.75   small-spectrum slope=0.937497
Threshold entropy ratios: 1.26741 1.13784 1.08062 1.04882
Counting control passed on all 32 patterns at nine settings
```

The check constructs **optical kets** in an orthonormal two-state basis before building the label matrix. It distributes each entry equally among the actions that are safe for both of its labels. This reconstructs the [five conditional states](../science/receiver.md) independently of the displayed multipliers. Their mean, trace, support and eigenvalues are checked. At overlap 0.751 the construction must lose positivity. Extending the threshold too far would fail this test.

At vacancy probability 0.000001 the difference of small spectral masses, divided by the vacancy probability, agrees with the predicted coefficient within 0.00002. The entropy ratio converges much more slowly. The four entries use vacancy probabilities from 0.001 to one billionth, decreasing by factors of 100. The final check enumerates all occupancy patterns and recomputes [direct counting failure](../science/exclusion.md).

These checks cover local matrices and one detector baseline. They do not simulate a collective receiver on a large array or establish the asymptotic rates. Those statements use the [entropy converse](../science/converse.md) and [covering proof](../science/receiver.md).

## Common-phase sectors

Run `python3 verification/check_phase.py` with NumPy. Each row prints a bright mean and the half trace error after summing over total counts with a dark Poisson mean of one. The retained mass is checked to within 10⁻¹². The script compares with the analytical bound and verifies that independent number measurements would remove a large off-diagonal element. It tests the sector operation on a small example. The [full-image argument](../science/shared-phase.md) separately averages over vacancies.
