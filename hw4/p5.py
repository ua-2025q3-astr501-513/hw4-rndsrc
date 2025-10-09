from hw4 import *

import numpy as np
from tqdm import tqdm
from matplotlib import pyplot as plt

def main(
    dt   = 0.01,      # time step
    Nt   = 100,       # number of time steps
    skip = 10,        # number of steps to skip output
    L    = 2 * np.pi, # domain size
    N    = 128,       # number of spacial grid points
    nu   = 0.001,     # viscosity
    mu   = 0.0,       # Ekman damping
    beta = 0.0,       # Coriolis parameter
):
    step  = Stepper(L, N, nu, mu, beta)
    Omega = init(step, 0.5)

    # Time-stepping loop
    for n in tqdm(range(Nt//skip)):
        plot(step, Omega)
        plt.savefig(f'{n:04d}.png')
        plt.close()

        for _ in range(skip):
            Omega = step(Omega, dt)

    plot(step, Omega)
    plt.savefig(f'{n+1:04d}.png')

if __name__ == "__main__":
    main()
