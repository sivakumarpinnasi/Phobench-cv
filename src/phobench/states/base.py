"""Base quantum state abstractions and quadrature conventions."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class QuadratureConvention:
    """Documented quadrature convention.

    Default convention:
        x = (a + a†) / sqrt(2)
        p = (a - a†) / (i * sqrt(2))
        [x, p] = i  (hbar = 1.0)
        V_vac = 0.5 * I
    """

    name: str = "standard_hbar_1"
    hbar: float = 1.0

    @property
    def vacuum_variance(self) -> float:
        """Single-mode vacuum quadrature variance."""
        return 0.5 * self.hbar


@dataclass(frozen=True)
class StateMetadata:
    """Metadata describing a continuous-variable quantum state."""

    modes: int
    representation: Literal["gaussian", "fock_vector", "density_matrix"]
    convention: QuadratureConvention = QuadratureConvention()
    cutoff: int | None = None
