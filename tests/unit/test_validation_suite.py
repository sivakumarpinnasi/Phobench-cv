"""Tests for the Photonic Validation Suite (detector binning & marginals)."""

import math

from phobench.validation import (
    bin_photon_counts,
    binned_tvd_test,
    marginal_mode_distribution,
)


def test_bin_photon_counts_and_tvd() -> None:
    observed = {"0,0": 500, "1,1": 300, "2,0": 150, "0,2": 50}
    reference = {"0,0": 0.5, "1,1": 0.3, "2,0": 0.15, "0,2": 0.05}

    # Bin by total photon number
    def total_photons(outcome: str) -> str:
        return str(sum(int(x) for x in outcome.split(",")))

    binned = bin_photon_counts(observed, total_photons)
    assert binned == {"0": 500, "2": 500}

    res = binned_tvd_test(observed, reference, total_photons, threshold=0.05)
    assert res.data_integrity_ok is True
    assert res.passed is True
    assert math.isclose(res.binned_tvd, 0.0, abs_tol=1e-12)


def test_marginal_mode_distribution() -> None:
    counts = {"0,1": 250, "1,0": 750}
    m0 = marginal_mode_distribution(counts, mode_index=0)
    assert math.isclose(m0[0], 0.25, abs_tol=1e-12)
    assert math.isclose(m0[1], 0.75, abs_tol=1e-12)
