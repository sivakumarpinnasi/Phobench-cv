"""Sequential noise channel composition."""

from __future__ import annotations

from typing import Any

from phobench.noise.base import NoiseChannel


class NoisePipeline:
    """Apply an ordered sequence of compatible noise channels."""

    def __init__(self, channels: list[NoiseChannel] | None = None) -> None:
        self.channels: list[NoiseChannel] = list(channels or [])

    @property
    def channel_names(self) -> list[str]:
        return [ch.name for ch in self.channels]

    def apply(self, target: Any) -> Any:
        """Apply channels sequentially in documented order."""
        current = target
        for channel in self.channels:
            current = channel.apply(current)
        return current
