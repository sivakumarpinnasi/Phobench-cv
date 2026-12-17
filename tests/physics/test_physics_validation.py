"""Mandatory physics validation tests (PRD Section 23.2)."""

import math

import numpy as np
import pytest

from phobench.core.exceptions import PhysicsValidationError
from phobench.noise import (
    NoisePipeline,
    OpticalLossChannel,
    PNRDetectorEfficiency,
    SingleModeSqueezing,
)
from phobench.states import GaussianState


def test_vacuum_state_properties() -> None:
    """Test 1: Vacuum state first moments, covariance, and physicality."""
    vac = GaussianState.vacuum(modes=2)
    assert np.allclose(vac.d, np.zeros(4))
    assert np.allclose(vac.V, 0.5 * np.eye(4))
    assert vac.is_physical()


def test_unphysical_covariance_rejected() -> None:
    """Uncertainty relation V + i*Omega/2 >= 0 must reject sub-vacuum covariance."""
    with pytest.raises(PhysicsValidationError):
        GaussianState(np.zeros(2), 0.1 * np.eye(2))


def test_optical_loss_identity_and_complete_loss() -> None:
    """Tests 2 & 3: eta=1 is identity; eta=0 produces vacuum."""
    squeezed = SingleModeSqueezing(r=0.7).apply(GaussianState.vacuum(modes=1))
    squeezed.d[0] = 1.2

    out_id = OpticalLossChannel(1.0).apply(squeezed)
    assert np.allclose(out_id.d, squeezed.d)
    assert np.allclose(out_id.V, squeezed.V)

    out_zero = OpticalLossChannel(0.0).apply(squeezed)
    vac = GaussianState.vacuum(modes=1)
    assert np.allclose(out_zero.d, vac.d)
    assert np.allclose(out_zero.V, vac.V)
    assert out_zero.is_physical()


def test_gaussian_squeezing_analytical() -> None:
    """Test 4: Single-mode squeezing matches analytical quadrature variances."""
    r = 0.5
    out = SingleModeSqueezing(r=r, phase=0.0).apply(GaussianState.vacuum(modes=1))
    expected_v = np.diag([0.5 * math.exp(-2.0 * r), 0.5 * math.exp(2.0 * r)])
    assert np.allclose(out.V, expected_v, atol=1e-12)
    assert out.is_physical()


def test_pnr_detector_efficiency_boundaries_and_normalization() -> None:
    """Test 5: Binomial PNR detector model normalization and eta=0, eta=1 boundaries."""
    p_in = np.array([0.2, 0.5, 0.3, 0.0])

    p_ideal = PNRDetectorEfficiency(1.0).apply(p_in)
    assert np.allclose(p_ideal, p_in)

    p_zero = PNRDetectorEfficiency(0.0).apply(p_in)
    assert np.allclose(p_zero, np.array([1.0, 0.0, 0.0, 0.0]))

    p_half = PNRDetectorEfficiency(0.5).apply(p_in)
    assert math.isclose(float(np.sum(p_half)), 1.0, abs_tol=1e-12)
    assert np.all(p_half >= 0.0)


def test_noise_pipeline_composition() -> None:
    """Sequential squeezing + optical loss preserves physicality and ordering."""
    pipeline = NoisePipeline([SingleModeSqueezing(r=0.4), OpticalLossChannel(0.8)])
    assert pipeline.channel_names == ["single_mode_squeezing", "optical_loss"]
    out = pipeline.apply(GaussianState.vacuum(modes=1))
    assert out.is_physical()
