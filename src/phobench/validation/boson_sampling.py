"""Boson-sampling experimental validation using detector binning and marginalization.

References:
- Correa Anguita et al., Quantum Sci. Technol. (2025), DOI:10.1088/2058-9565/adecbc
- Mezher & Mansfield (2022), arXiv:2202.04735
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import numpy as np

from phobench.core.exceptions import ConfigurationError
from phobench.metrics.distributions import total_variation_distance


@dataclass(frozen=True)
class ValidationResult:
    """Structured validation output separating data integrity from consistency."""

    test_name: str
    data_integrity_ok: bool
    binned_tvd: float
    passed: bool
    threshold: float
    caveat: str = (
        "Passing a binned statistical test indicates consistency with the tested "
        "hypothesis under the selected binning; it is not proof of quantum advantage."
    )


def bin_photon_counts(
    counts: dict[str, int],
    bin_fn: Callable[[str], str],
) -> dict[str, int]:
    """Aggregate photon-counting outcomes into detector bins using `bin_fn`."""
    if not counts:
        raise ConfigurationError("counts must be non-empty.")
    binned: dict[str, int] = {}
    for outcome, count in counts.items():
        if count < 0:
            raise ConfigurationError(f"Negative count {count} for outcome {outcome!r}.")
        b = bin_fn(outcome)
        binned[b] = binned.get(b, 0) + count
    return binned


def marginal_mode_distribution(counts: dict[str, int], mode_index: int) -> dict[int, float]:
    """Compute normalized marginal photon-number distribution for a single optical mode."""
    if not counts:
        raise ConfigurationError("counts must be non-empty.")
    total = sum(counts.values())
    if total <= 0:
        raise ConfigurationError("Total counts must be > 0.")
    marginal: dict[int, int] = {}
    for outcome, count in counts.items():
        parts = outcome.split(",")
        if mode_index < 0 or mode_index >= len(parts):
            raise ConfigurationError(f"mode_index {mode_index} out of range for {outcome!r}.")
        n_photons = int(parts[mode_index])
        marginal[n_photons] = marginal.get(n_photons, 0) + count
    return {k: v / total for k, v in sorted(marginal.items())}


def binned_tvd_test(
    observed_counts: dict[str, int],
    reference_distribution: dict[str, float],
    bin_fn: Callable[[str], str],
    *,
    threshold: float = 0.15,
) -> ValidationResult:
    """Compare observed counts against a reference distribution after detector binning."""
    obs_binned = bin_photon_counts(observed_counts, bin_fn)
    total_obs = sum(obs_binned.values())
    if total_obs <= 0:
        raise ConfigurationError("Total observed counts must be > 0.")

    ref_binned: dict[str, float] = {}
    for outcome, prob in reference_distribution.items():
        b = bin_fn(outcome)
        ref_binned[b] = ref_binned.get(b, 0.0) + float(prob)

    keys = sorted(set(obs_binned) | set(ref_binned))
    p = np.array([obs_binned.get(k, 0) / total_obs for k in keys], dtype=np.float64)
    q_raw = np.array([ref_binned.get(k, 0.0) for k in keys], dtype=np.float64)
    q = q_raw / np.sum(q_raw)

    tvd = total_variation_distance(p, q)
    return ValidationResult(
        test_name="binned_tvd_test",
        data_integrity_ok=True,
        binned_tvd=tvd,
        passed=tvd <= threshold,
        threshold=threshold,
    )
