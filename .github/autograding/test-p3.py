from hw4 import Grids, init, plot
import numpy as np
from matplotlib import pyplot as plt
import pytest

grids     = Grids(2 * np.pi, 8)
Omega_ref     = np.zeros(8, dtype=np.complex64)
Omega_ref[ 1] = 38.627417+16.j
Omega_ref[-1] = 38.627417-16.j

def test_step():

    Omega = init(grids, 0)

    assert Omega[:,0 ] == pytest.approx(Omega_ref)
    assert Omega[:,1:] == pytest.approx(0)

def test_plot():

    Omega = init(grids, 0.5)

    plot(grids, Omega, skip=1)
    plt.savefig('test_plot.png')
    plt.close()
