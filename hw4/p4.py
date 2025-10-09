from hw4 import Grids, Jdet, twothird
from numpy.fft import fft2, ifft2

class Stepper(Grids):

    def __init__(self, L, N, nu, mu, beta):
        super().__init__(L, N)

        self.nu   = nu
        self.mu   = mu
        self.beta = beta

    def nonlinear(self, Omega):
        # Obtain stream function
        Psi = self.ikk * Omega

        # Compute nonlinear term (Jacobian determinant)
        J = Jdet(self, Psi, Omega)
        J = twothird(J)  # apply 2/3 rule

        return J

    def __call__(self, Omega, dt):

        # Explicit RK4
        k1 = self.nonlinear(Omega                )
        k2 = self.nonlinear(Omega + 0.5 * dt * k1)
        k3 = self.nonlinear(Omega + 0.5 * dt * k2)
        k4 = self.nonlinear(Omega +       dt * k3)
        Omega += dt * (k1/6 + k2/3 + k3/3 + k4/6)

        # Implicit backward Euler
        Omega /= 1 + dt * (self.nu*self.kk + self.mu - (1j*self.beta) * (self.kx*self.ikk))

        return Omega
