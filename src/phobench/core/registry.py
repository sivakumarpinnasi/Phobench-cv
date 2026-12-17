"""Generic typed registry with explicit duplicate handling."""

from __future__ import annotations

from typing import Generic, TypeVar

from phobench.core.exceptions import RegistryError

T = TypeVar("T")


class Registry(Generic[T]):
    """In-memory registry for circuits, backends, noise models, and metrics."""

    def __init__(self, kind: str) -> None:
        self._kind = kind
        self._items: dict[str, T] = {}

    def register(self, name: str, item: T, *, overwrite: bool = False) -> None:
        """Register an item under `name`, rejecting duplicates unless `overwrite=True`."""
        if not name:
            raise RegistryError(f"{self._kind} name must be non-empty.")
        if name in self._items and not overwrite:
            raise RegistryError(f"{self._kind} {name!r} is already registered.")
        self._items[name] = item

    def get(self, name: str) -> T:
        """Retrieve a registered item by name."""
        if name not in self._items:
            raise RegistryError(f"{self._kind} {name!r} is not registered.")
        return self._items[name]

    def list(self) -> list[str]:
        """Return sorted list of registered item names."""
        return sorted(self._items.keys())

    def __contains__(self, name: str) -> bool:
        return name in self._items
