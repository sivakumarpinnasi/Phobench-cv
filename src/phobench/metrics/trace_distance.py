"""Quantum trace distance metric."""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

from phobench.core.exceptions import ConfigurationError


def trace_distance(rho: NDArray[np.complex128], sigma: NDArray[np.complex128]) -> float:
    """Compute trace distance D(rho, sigma) = 0.5 * Tr(|rho - sigma|)."""
    rho_arr = np.asarray(rho, dtype=np.complex128)
    sigma_arr = np.asarray(sigma, dtype=np.complex128)
    if rho_arr.shape != sigma_arr.shape or rho_arr.ndim != 2 or rho_arr.shape[0] != rho_arr.shape[1]:
        raise ConfigurationError("rho and sigma must be square matrices of identical shape.")
    diff = rho_arr - sigma_arr
    eigvals = np.linalg.eigvalsh(0.5 * (diff + diff.conj().T))
    return float(np.clip(0.5 * np.sum(np.abs(eigvals)), 0.0, 1.0))
