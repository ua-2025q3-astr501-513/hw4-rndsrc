import numpy as np
from functools import cached_property

class Grids:

    def __init__(self, L, N):

        x       = np.linspace(-L/2, L/2, N, endpoint=False)
        x, y    = np.meshgrid(x, x)

        k       = np.fft.fftfreq(N, d=L/N) * 2 * np.pi
        kx, ky  = np.meshgrid(k, k)

        self.x  = x
        self.y  = y
        self.kx = kx
        self.ky = ky

    @cached_property
    def kk(self):
        return self.kx * self.kx + self.ky * self.ky

    @cached_property
    def ikk(self):
        _ikk = 1 / (self.kk + 1e-16)
        _ikk[0,0] = 0
        return _ikk
