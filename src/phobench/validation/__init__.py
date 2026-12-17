"""Photonic experimental validation suite."""

from phobench.validation.boson_sampling import (
    ValidationResult,
    bin_photon_counts,
    binned_tvd_test,
    marginal_mode_distribution,
)

__all__ = [
    "ValidationResult",
    "bin_photon_counts",
    "binned_tvd_test",
    "marginal_mode_distribution",
]
