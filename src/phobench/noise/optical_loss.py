"""Bosonic pure-loss optical channel."""

from __future__ import annotations

import math

import numpy as np

from phobench.core.exceptions import ConfigurationError, UnsupportedOperationError
from phobench.noise.base import NoiseChannel
from phobench.states.gaussian import GaussianState


class OpticalLossChannel(NoiseChannel):
    """Bosonic pure-loss channel with transmissivity 0 <= eta <= 1.

    For Gaussian states:
        d_out = sqrt(eta) * d_in
        V_out = eta * V_in + (1 - eta) * V_vac
    """

    name = "optical_loss"

    def __init__(self, transmissivity: float) -> None:
        if not 0.0 <= transmissivity <= 1.0:
            raise ConfigurationError(f"transmissivity must be in [0, 1], got {transmissivity}")
        self.transmissivity = float(transmissivity)

    def apply(self, state: GaussianState) -> GaussianState:
        """Apply pure loss uniformly to all modes of a GaussianState."""
        if not isinstance(state, GaussianState):
            raise UnsupportedOperationError(
                f"OpticalLossChannel requires GaussianState, got {type(state).__name__}"
            )
        eta = self.transmissivity
        d_out = math.sqrt(eta) * state.d
        v_vac = state.metadata.convention.vacuum_variance * np.eye(2 * state.modes)
        v_out = eta * state.V + (1.0 - eta) * v_vac
        return GaussianState(d_out, v_out, convention=state.metadata.convention)
