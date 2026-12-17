"""Detector inefficiency models."""

from __future__ import annotations

import math

import numpy as np
from numpy.typing import NDArray

from phobench.core.exceptions import ConfigurationError
from phobench.noise.base import NoiseChannel


class PNRDetectorEfficiency(NoiseChannel):
    """Inefficient photon-number-resolving (PNR) detector using binomial loss:

        P(m | n, eta) = C(n, m) * eta^m * (1 - eta)^(n - m)
    """

    name = "pnr_detector_efficiency"

    def __init__(self, efficiency: float) -> None:
        if not 0.0 <= efficiency <= 1.0:
            raise ConfigurationError(f"efficiency must be in [0, 1], got {efficiency}")
        self.efficiency = float(efficiency)

    def apply(self, distribution: NDArray[np.float64]) -> NDArray[np.float64]:
        """Transform an incident photon-number distribution P(n) into P_detected(m)."""
        p_in = np.asarray(distribution, dtype=np.float64)
        if p_in.ndim != 1 or p_in.size == 0:
            raise ConfigurationError("distribution must be a non-empty 1D array.")
        if np.any(p_in < 0.0) or not math.isclose(float(np.sum(p_in)), 1.0, abs_tol=1e-6):
            raise ConfigurationError("distribution must be non-negative and normalized to 1.")

        cutoff = p_in.size
        eta = self.efficiency
        p_out = np.zeros(cutoff, dtype=np.float64)
        for m in range(cutoff):
            total = 0.0
            for n in range(m, cutoff):
                prob_m_given_n = math.comb(n, m) * (eta**m) * ((1.0 - eta) ** (n - m))
                total += float(p_in[n]) * prob_m_given_n
            p_out[m] = total
        return p_out
