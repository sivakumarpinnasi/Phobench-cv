"""Backend capability declarations."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class BackendCapabilities:
    """Explicit declaration of a simulation backend's capabilities and limitations."""

    name: str
    version: str
    supported_operations: tuple[str, ...] = ()
    state_representations: tuple[str, ...] = ()
    measurement_methods: tuple[str, ...] = ()
    supported_noise_models: tuple[str, ...] = ()
    numerical_precision: str = "float64"
    limitations: tuple[str, ...] = field(default_factory=tuple)
