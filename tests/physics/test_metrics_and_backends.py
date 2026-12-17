"""Physics validation tests for metrics (Tests 6, 7, 8) and backend interface."""

import math

import numpy as np

from phobench.backends import StrawberryFieldsBackend
from phobench.metrics import (
    density_matrix_fidelity,
    pure_state_fidelity,
    total_variation_distance,
    trace_distance,
)


def test_fidelity_identical_and_orthogonal() -> None:
    """Test 6: Same state -> 1, orthogonal pure states -> 0, bounds [0, 1]."""
    psi0 = np.array([1.0, 0.0], dtype=np.complex128)
    psi1 = np.array([0.0, 1.0], dtype=np.complex128)
    assert math.isclose(pure_state_fidelity(psi0, psi0), 1.0, abs_tol=1e-12)
    assert math.isclose(pure_state_fidelity(psi0, psi1), 0.0, abs_tol=1e-12)

    rho0 = np.outer(psi0, psi0.conj())
    rho1 = np.outer(psi1, psi1.conj())
    assert math.isclose(density_matrix_fidelity(rho0, rho0), 1.0, abs_tol=1e-9)
    assert math.isclose(density_matrix_fidelity(rho0, rho1), 0.0, abs_tol=1e-9)


def test_trace_distance_bounds() -> None:
    """Test 7: Identical states -> 0, orthogonal -> 1, bounds [0, 1]."""
    rho0 = np.array([[1.0, 0.0], [0.0, 0.0]], dtype=np.complex128)
    rho1 = np.array([[0.0, 0.0], [0.0, 1.0]], dtype=np.complex128)
    assert math.isclose(trace_distance(rho0, rho0), 0.0, abs_tol=1e-12)
    assert math.isclose(trace_distance(rho0, rho1), 1.0, abs_tol=1e-12)


def test_total_variation_distance_bounds() -> None:
    """Test 8: Identical distributions -> 0, disjoint -> 1."""
    p = np.array([0.3, 0.7])
    q = np.array([0.3, 0.7])
    r = np.array([1.0, 0.0])
    s = np.array([0.0, 1.0])
    assert math.isclose(total_variation_distance(p, q), 0.0, abs_tol=1e-12)
    assert math.isclose(total_variation_distance(r, s), 1.0, abs_tol=1e-12)


def test_strawberryfields_backend_capabilities() -> None:
    """Backend capabilities must be inspectable even if Strawberry Fields is not installed."""
    backend = StrawberryFieldsBackend()
    caps = backend.capabilities()
    assert caps.name == "strawberryfields"
    assert "optical_loss" in caps.supported_noise_models
