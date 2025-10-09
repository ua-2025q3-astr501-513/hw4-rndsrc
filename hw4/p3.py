from hw4 import twothird, vel
import numpy as np
from numpy.fft import fft2, ifft2
from matplotlib import pyplot as plt

def init(grids, scale):
    ux = np.where(grids.y >= 0, 1, -1)  # example initial vorticity
    uy = np.random.normal(scale=scale, size=grids.x.shape)

    Omega = 1j * grids.kx * fft2(uy) - 1j  * grids.ky * fft2(ux)

    return twothird(Omega)

def plot(grids, Omega, skip=4):
    hx  = (grids.x[0,1] - grids.x[0,0]) / 2
    hy  = (grids.y[1,0] - grids.y[1,0]) / 2
    ext = [
        grids.x[0,0]-hx, grids.x[0,-1]+hx,
        grids.y[0,0]-hx, grids.y[-1,0]+hx,
    ]

    Psi = grids.ikk * Omega

    psi = ifft2(Psi).real
    plt.imshow(psi, origin='lower', extent=ext)

    ux, uy = vel(grids, Psi)
    plt.quiver(grids.x[::skip,::skip], grids.y[::skip,::skip],
                    ux[::skip,::skip],      uy[::skip,::skip])
