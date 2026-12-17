"""Abstract simulation backend interface."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from phobench.backends.capabilities import BackendCapabilities


class Backend(ABC):
    """Abstract base class for photonic quantum simulation backends."""

    @abstractmethod
    def capabilities(self) -> BackendCapabilities:
        """Return declared backend capabilities and limitations."""

    @abstractmethod
    def compile(self, circuit: Any, configuration: dict[str, Any]) -> Any:
        """Compile a PhoBench circuit into a backend-native program."""

    @abstractmethod
    def run(self, compiled_circuit: Any, configuration: dict[str, Any]) -> Any:
        """Execute a compiled circuit."""

    @abstractmethod
    def get_state(self) -> Any:
        """Return the resulting quantum state if supported."""

    @abstractmethod
    def get_measurements(self) -> Any:
        """Return measurement samples or distributions."""

    @abstractmethod
    def metadata(self) -> dict[str, Any]:
        """Return backend execution metadata."""
