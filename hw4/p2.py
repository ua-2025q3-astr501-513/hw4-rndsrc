from numpy.fft import fft2, ifft2

def vel(grids, Psi):
    psi_x = ifft2(1j * grids.kx * Psi).real
    psi_y = ifft2(1j * grids.ky * Psi).real
    return psi_y, -psi_x

def Jdet(grids, Psi, Omega):
    ux, uy  = vel(grids, Psi)
    omega_x = ifft2(1j * grids.kx * Omega).real
    omega_y = ifft2(1j * grids.ky * Omega).real
    return -fft2(ux * omega_x + uy * omega_y)

def twothird(F):
    Nx, Ny = F.shape
    lx = Nx // 3
    ly = Ny // 3
    F[ly:-ly+1, :] = 0
    F[:, lx:-lx+1] = 0
    return F
