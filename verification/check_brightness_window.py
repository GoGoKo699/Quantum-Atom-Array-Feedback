"""Evaluate reflected-basis error and compare two reference estimates."""

from math import exp, log, sqrt


def local_error(r):
    # Canonical signal columns under the two eigenspaces of the Gram matrix.
    high, low = sqrt(1 + 4*r), sqrt(1-r)
    failures = []
    for i in range(5):
        column = [low * (i == j) + (high - low) / 5 for j in range(5)]
        basis = [2/5 - (i == j) for j in range(5)]
        assert abs(sum(x*x for x in column) - 1) < 1e-12
        overlap = sum(x*y for x, y in zip(column, basis))
        failures.append(overlap**2)
    assert max(failures) - min(failures) < 1e-12
    return max(failures)


assert local_error(0.75) < 1e-28
h = 10**8
success = (1 - local_error(0.75 + 1/sqrt(h)))**h
assert abs(success - exp(-1)) < 0.001
for n in (10**4, 10**8, 10**12):
    h = round(n**0.75)
    mu = log(4/3)
    mean = mu * h * (1 - h/(5*n))
    bright = mu * (5*n) * (1 - h/(5*n))**2
    centered = (mean + (mean - round(mean))**2) / bright
    raw = (mean + mean**2) / bright
    assert centered < 0.03 and raw > 1
print(f"Success {success:.6f}, squared bounds {centered:.7f} and {raw:.3f}. OK")
