"""Abstract base class for physical noise and transformation channels."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class NoiseChannel(ABC):
    """Base class for documented physical noise models."""

    name: str

    @abstractmethod
    def apply(self, target: Any) -> Any:
        """Apply the channel to a compatible state or distribution."""
