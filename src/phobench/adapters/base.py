"""Adapter interface for generating native quantum SDK execution scripts."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from phobench.benchmarks import Benchmark


@dataclass(frozen=True)
class AdapterCapabilities:
    """Declared capabilities and constraints of a script-generation target."""

    name: str
    version: str
    supported_operations: tuple[str, ...]
    supported_measurements: tuple[str, ...]
    dependencies: tuple[str, ...] = ()
    limitations: tuple[str, ...] = field(default_factory=tuple)


class TargetAdapter(ABC):
    """Abstract base class for native SDK script generators."""

    @abstractmethod
    def capabilities(self) -> AdapterCapabilities:
        """Return declared capabilities and dependencies."""

    @abstractmethod
    def validate_compatibility(self, benchmark: Benchmark) -> None:
        """Raise UnsupportedOperationError if benchmark is incompatible."""

    @abstractmethod
    def generate_script(
        self,
        benchmark: Benchmark,
        experiment_id: str,
        shots: int,
        seed: int,
        parameters: dict[str, Any],
    ) -> str:
        """Generate standalone Python script for the target SDK."""
