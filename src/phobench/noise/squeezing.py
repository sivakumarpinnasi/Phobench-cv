"""Single-mode squeezing operation and parameter helpers."""

from __future__ import annotations

import math

import numpy as np

from phobench.core.exceptions import ConfigurationError, UnsupportedOperationError
from phobench.noise.base import NoiseChannel
from phobench.states.gaussian import GaussianState


class SingleModeSqueezing(NoiseChannel):
    """Single-mode squeezing S(r, phase) = exp[ r/2 * (e^{-i*phase} a^2 - e^{i*phase} a†^2) ].

    For phase = 0 and vacuum input:
        Var(x) = V_vac * exp(-2r)
        Var(p) = V_vac * exp(+2r)
    """

    name = "single_mode_squeezing"

    def __init__(self, r: float, phase: float = 0.0, mode: int = 0) -> None:
        if mode < 0:
            raise ConfigurationError(f"mode must be >= 0, got {mode}")
        self.r = float(r)
        self.phase = float(phase)
        self.mode = mode

    @property
    def squeezing_db(self) -> float:
        """Squeezing strength in decibels: 10 * log10(exp(2 * |r|))."""
        return 10.0 * math.log10(math.exp(2.0 * abs(self.r)))

    def apply(self, state: GaussianState) -> GaussianState:
        """Apply single-mode squeezing symplectic matrix to `self.mode`."""
        if not isinstance(state, GaussianState):
            raise UnsupportedOperationError(
                f"SingleModeSqueezing requires GaussianState, got {type(state).__name__}"
            )
        if self.mode >= state.modes:
            raise ConfigurationError(f"mode {self.mode} out of range for {state.modes}-mode state")

        c = math.cosh(self.r)
        s = math.sinh(self.r)
        cos_p = math.cos(self.phase)
        sin_p = math.sin(self.phase)
        s_single = np.array(
            [
                [c - s * cos_p, -s * sin_p],
                [-s * sin_p, c + s * cos_p],
            ],
            dtype=np.float64,
        )
        symp = np.eye(2 * state.modes, dtype=np.float64)
        idx = 2 * self.mode
        symp[idx : idx + 2, idx : idx + 2] = s_single

        d_out = symp @ state.d
        v_out = symp @ state.V @ symp.T
        return GaussianState(d_out, v_out, convention=state.metadata.convention)
