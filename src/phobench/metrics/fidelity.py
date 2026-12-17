"""Quantum state fidelity metrics."""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray
from scipy.linalg import sqrtm

from phobench.core.exceptions import ConfigurationError


def pure_state_fidelity(psi: NDArray[np.complex128], phi: NDArray[np.complex128]) -> float:
    """Compute pure-state fidelity F = |<psi|phi>|^2."""
    psi_arr = np.asarray(psi, dtype=np.complex128)
    phi_arr = np.asarray(phi, dtype=np.complex128)
    if psi_arr.shape != phi_arr.shape or psi_arr.ndim != 1:
        raise ConfigurationError("psi and phi must be 1D state vectors of identical shape.")
    overlap = np.vdot(psi_arr, phi_arr)
    return float(np.clip(np.abs(overlap) ** 2, 0.0, 1.0))


def density_matrix_fidelity(rho: NDArray[np.complex128], sigma: NDArray[np.complex128]) -> float:
    """Compute squared Uhlmann fidelity: F(rho, sigma) = [Tr(sqrt(sqrt(rho) sigma sqrt(rho)))]^2."""
    rho_arr = np.asarray(rho, dtype=np.complex128)
    sigma_arr = np.asarray(sigma, dtype=np.complex128)
    if rho_arr.shape != sigma_arr.shape or rho_arr.ndim != 2 or rho_arr.shape[0] != rho_arr.shape[1]:
        raise ConfigurationError("rho and sigma must be square matrices of identical shape.")
    sqrt_rho = sqrtm(rho_arr)
    inner = sqrtm(sqrt_rho @ sigma_arr @ sqrt_rho)
    val = float(np.real(np.trace(inner)) ** 2)
    return float(np.clip(val, 0.0, 1.0))
