from math import exp, sqrt
import numpy as np

def amplitudes(mean,n):
    c=np.zeros(n)
    c[0]=exp(-mean/2)
    for j in range(1,n):
        c[j]=c[j-1]*sqrt(mean/j)
    return c

for b2 in [4,16,64]:
    bright=amplitudes(b2,220)
    dark=amplitudes(1,32)
    assert abs(bright@bright-1)<1e-12 and abs(dark@dark-1)<1e-12
    rho=np.zeros((32,32),complex)
    for t in range(252):
        v=np.zeros(32,complex)
        for k in range(32):
            if 0<=t-k<220:
                v[k]=dark[k]*bright[t-k]*np.exp(0.73j*t)
        rho+=np.outer(v,v.conj())
    ideal=np.outer(dark,dark)
    err=np.abs(np.linalg.eigvalsh(rho-ideal)).sum()/2
    assert err<=sqrt(2/b2)
    assert abs(rho[0,1])>.3
    # Measuring both counts independently destroys the off-diagonal entry.
    assert abs(np.diag(np.diag(rho))[0,1]-ideal[0,1])>.35
    print(b2,round(err,7))
