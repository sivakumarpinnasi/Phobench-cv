"""Discrete output-distribution comparison metrics."""

from __future__ import annotations

import math

import numpy as np
from numpy.typing import NDArray

from phobench.core.exceptions import ConfigurationError


def total_variation_distance(p: NDArray[np.float64], q: NDArray[np.float64]) -> float:
    """Compute Total Variation Distance: TV(P, Q) = 0.5 * sum_x |P(x) - Q(x)|."""
    p_arr = np.asarray(p, dtype=np.float64)
    q_arr = np.asarray(q, dtype=np.float64)
    if p_arr.shape != q_arr.shape or p_arr.ndim != 1 or p_arr.size == 0:
        raise ConfigurationError("P and Q must be non-empty 1D arrays of identical shape.")
    for name, arr in (("P", p_arr), ("Q", q_arr)):
        if np.any(arr < 0.0) or not math.isclose(float(np.sum(arr)), 1.0, abs_tol=1e-6):
            raise ConfigurationError(f"Distribution {name} must be non-negative and normalized.")
    return float(0.5 * np.sum(np.abs(p_arr - q_arr)))
