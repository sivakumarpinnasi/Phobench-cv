"""Native SDK script-generation adapters."""

from phobench.adapters.base import AdapterCapabilities, TargetAdapter
from phobench.adapters.braket import BraketAdapter
from phobench.adapters.ojanvu import OjanvuAdapter
from phobench.adapters.perceval import PercevalAdapter
from phobench.adapters.piquasso import PiquassoAdapter
from phobench.adapters.qiskit import QiskitAdapter
from phobench.adapters.strawberryfields import StrawberryFieldsAdapter
from phobench.core.exceptions import RegistryError

_ADAPTERS: dict[str, TargetAdapter] = {
    "braket": BraketAdapter(),
    "ojanvu": OjanvuAdapter(),
    "perceval": PercevalAdapter(),
    "piquasso": PiquassoAdapter(),
    "qiskit": QiskitAdapter(),
    "strawberryfields": StrawberryFieldsAdapter(),
}


def get_adapter(name: str) -> TargetAdapter:
    """Retrieve a registered target adapter by name."""
    if name not in _ADAPTERS:
        available = ", ".join(sorted(_ADAPTERS))
        raise RegistryError(f"Unknown export target {name!r}. Available: {available}")
    return _ADAPTERS[name]


def list_adapters() -> list[str]:
    """Return sorted list of registered export target names."""
    return sorted(_ADAPTERS)


__all__ = [
    "AdapterCapabilities",
    "BraketAdapter",
    "OjanvuAdapter",
    "PercevalAdapter",
    "PiquassoAdapter",
    "QiskitAdapter",
    "StrawberryFieldsAdapter",
    "TargetAdapter",
    "get_adapter",
    "list_adapters",
]
