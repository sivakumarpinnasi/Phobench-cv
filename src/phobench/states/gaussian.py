"""Gaussian quantum state representation and physicality validation."""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

from phobench.core.exceptions import PhysicsValidationError
from phobench.states.base import QuadratureConvention, StateMetadata


def symplectic_form(modes: int) -> NDArray[np.float64]:
    """Return the 2n x 2n symplectic form Omega for (x1, p1, x2, p2, ...) ordering."""
    if modes < 1:
        raise ValueError("modes must be >= 1")
    block = np.array([[0.0, 1.0], [-1.0, 0.0]], dtype=np.float64)
    return np.kron(np.eye(modes, dtype=np.float64), block)


class GaussianState:
    """n-mode Gaussian state represented by first moments `d` and covariance `V`."""

    def __init__(
        self,
        first_moments: NDArray[np.float64],
        covariance: NDArray[np.float64],
        convention: QuadratureConvention | None = None,
        *,
        validate: bool = True,
    ) -> None:
        self.d = np.asarray(first_moments, dtype=np.float64)
        self.V = np.asarray(covariance, dtype=np.float64)
        if self.d.ndim != 1 or self.d.size % 2 != 0:
            raise PhysicsValidationError("first_moments must be a 1D vector of length 2*modes.")
        modes = self.d.size // 2
        if self.V.shape != (2 * modes, 2 * modes):
            raise PhysicsValidationError(
                f"covariance shape {self.V.shape} does not match {2 * modes}x{2 * modes}."
            )
        self.metadata = StateMetadata(
            modes=modes,
            representation="gaussian",
            convention=convention or QuadratureConvention(),
        )
        if validate and not self.is_physical():
            raise PhysicsValidationError("Gaussian state violates uncertainty relation V + i*Omega/2 >= 0.")

    @classmethod
    def vacuum(
        cls, modes: int = 1, convention: QuadratureConvention | None = None
    ) -> GaussianState:
        """Construct an n-mode vacuum state."""
        conv = convention or QuadratureConvention()
        d = np.zeros(2 * modes, dtype=np.float64)
        V = conv.vacuum_variance * np.eye(2 * modes, dtype=np.float64)
        return cls(d, V, convention=conv, validate=True)

    @property
    def modes(self) -> int:
        return self.metadata.modes

    def is_physical(self, tol: float = 1e-9) -> bool:
        """Check symmetry and Robertson-Schrödinger uncertainty relation V + i*hbar*Omega/2 >= 0."""
        if not np.allclose(self.V, self.V.T, atol=tol):
            return False
        omega = symplectic_form(self.modes)
        hbar = self.metadata.convention.hbar
        hermitian = self.V.astype(np.complex128) + 0.5j * hbar * omega
        eigvals = np.linalg.eigvalsh(hermitian)
        return bool(np.all(eigvals >= -tol))
