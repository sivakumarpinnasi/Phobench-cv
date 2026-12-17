"""Native SDK script-generation adapters."""

from phobench.adapters.base import AdapterCapabilities, TargetAdapter
from phobench.adapters.strawberryfields import StrawberryFieldsAdapter
from phobench.core.exceptions import RegistryError

_ADAPTERS: dict[str, TargetAdapter] = {
    "strawberryfields": StrawberryFieldsAdapter(),
}


def get_adapter(name: str) -> TargetAdapter:
    """Retrieve a registered target adapter by name."""
    if name not in _ADAPTERS:
        available = ", ".join(sorted(_ADAPTERS))
        raise RegistryError(f"Unknown export target {name!r}. Available: {available}")
    return _ADAPTERS[name]


__all__ = ["AdapterCapabilities", "StrawberryFieldsAdapter", "TargetAdapter", "get_adapter"]
