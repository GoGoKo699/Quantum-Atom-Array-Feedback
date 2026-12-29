"""Independent finite controls for the five-trap feedback calculation."""
import itertools
import math
import numpy as np

TOL = 3e-12


def signal(pattern, r):
    """Expand the optical state in the vacuum and orthogonal residual basis."""
    vec = np.ones(1)
    bright = np.array([math.sqrt(r), math.sqrt(1-r)])
    for hole in pattern:
        vec = np.kron(vec, [1., 0.] if hole else bright)
    return vec


def source(r, delta):
    patterns = [z for z in itertools.product(range(2), repeat=5) if sum(z) <= 1]
    prior = np.array([delta**sum(z)*(1-delta)**(5-sum(z)) for z in patterns])
    kets = np.stack([signal(z, r) for z in patterns])
    gram = kets @ kets.T
    np.testing.assert_allclose(gram[1:,1:], (1-r)*np.eye(5)+r, atol=TOL)
    amplitudes = kets * np.sqrt(prior/prior.sum())[:,None]
    tau = amplitudes @ amplitudes.T
    # Entry [j,k] may be assigned only to actions safe on both patterns.
    safe = np.logical_not(np.array(patterns).T)
    joint = safe[:, :, None] & safe[:, None, :]
    ensemble = tau * joint / joint.mean(axis=0)
    np.testing.assert_allclose(ensemble.mean(axis=0), tau, atol=TOL)
    np.testing.assert_allclose(np.trace(ensemble,axis1=1,axis2=2), 1, atol=TOL)
    for state, possible in zip(ensemble, safe):
        assert not state[~possible].any()
    return tau, ensemble


def small_mass(state):
    return 1-np.linalg.eigvalsh(state)[-1]


def entropy(state):
    e = np.linalg.eigvalsh(state)
    e = e[e>1e-15]
    return -e @ np.log2(e)


def threshold():
    for r in (0., .25, .5, .749, .75, .751, .80):
        tau, states = source(r, .01)
        eig = np.linalg.eigvalsh(states)
        if r <= .75:
            assert eig.min() > -TOL
        else:
            assert eig.min() < -1e-6
        if r == .75:
            assert np.all((eig > TOL).sum(axis=1)==2)
            assert (np.linalg.eigvalsh(tau)>TOL).sum()==6
    print("Positivity and support passed, conditional rank at threshold = 2")


def feedback():
    for r in (.25,.50,.75):
        delta = 1e-6
        tau, states = source(r,delta)
        slope = (small_mass(tau)-small_mass(states[0]))/delta
        assert abs(slope-5*r/4) < 2e-5
        print(f"r={r:.2f}   small-spectrum slope={slope:.6f}")
    ratios = []
    for delta in (1e-3,1e-5,1e-7,1e-9):
        tau, states = source(.75,delta)
        ratios.append((entropy(tau)-entropy(states[0]))/(delta*math.log2(1/delta)))
    assert all(a>b>15/16 for a,b in zip(ratios,ratios[1:]))
    print("Threshold entropy ratios:", " ".join(f"{x:.5f}" for x in ratios))


def counting():
    # Given any click, the action is safe. If all dark, always select slot 0.
    for r,delta in itertools.product((.2,.75,.9),(.01,.1,.3)):
        failure = 0.
        for z in itertools.product(range(2),repeat=5):
            holes = sum(z)
            prob = delta**holes * (1-delta)**(5-holes)
            if z[0]:
                failure += prob * r**(5-holes)
        assert abs(failure-delta*(delta+(1-delta)*r)**4) < TOL
    print("Counting control passed on all 32 patterns at nine settings")


if __name__ == "__main__":
    threshold()
    feedback()
    counting()
