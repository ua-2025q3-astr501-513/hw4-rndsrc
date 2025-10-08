from hw4 import Stepper, init
import numpy as np
import pytest

step = Stepper(2*np.pi, 8, 0.1, 0.01, 0.001)

Omega_ref     = np.zeros(8, dtype=np.complex64)
Omega_ref[ 1] = 34.79947477294551+14.414414414414413j
Omega_ref[-1] = 34.79947477294551-14.414414414414413j

def test_step():

    Omega = init(step, 0)
    Omega = step(Omega, dt=1)

    assert Omega[:,0 ] == pytest.approx(Omega_ref)
    assert Omega[:,1:] == pytest.approx(0)
