"""Strawberry Fields simulation backend adapter (lazy optional import)."""

from __future__ import annotations

from typing import Any

from phobench.backends.base import Backend
from phobench.backends.capabilities import BackendCapabilities
from phobench.core.exceptions import BackendError


def _import_sf() -> Any:
    try:
        import strawberryfields as sf
    except ImportError as exc:
        raise BackendError(
            "Strawberry Fields is not installed. Install with `pip install phobench-cv[sf]`."
        ) from exc
    return sf


class StrawberryFieldsBackend(Backend):
    """Adapter for Xanadu Strawberry Fields."""

    def __init__(self) -> None:
        self._last_result: Any = None

    def capabilities(self) -> BackendCapabilities:
        try:
            sf = _import_sf()
            version = getattr(sf, "__version__", "unknown")
        except BackendError:
            version = "not-installed"
        return BackendCapabilities(
            name="strawberryfields",
            version=version,
            supported_operations=("vacuum", "coherent", "squeezing", "beamsplitter", "phase_shift"),
            state_representations=("gaussian", "fock_vector", "density_matrix"),
            measurement_methods=("fock", "homodyne", "heterodyne"),
            supported_noise_models=("optical_loss",),
            limitations=("Fock engine requires finite cutoff truncation.",),
        )

    def compile(self, circuit: Any, configuration: dict[str, Any]) -> Any:
        _import_sf()
        return {"circuit": circuit, "configuration": configuration}

    def run(self, compiled_circuit: Any, configuration: dict[str, Any]) -> Any:
        sf = _import_sf()
        engine_name = configuration.get("engine", "gaussian")
        eng = sf.Engine(engine_name, backend_options=configuration.get("backend_options", {}))
        self._last_result = eng.run(compiled_circuit["circuit"])
        return self._last_result

    def get_state(self) -> Any:
        if self._last_result is None:
            raise BackendError("No simulation has been run yet.")
        return self._last_result.state

    def get_measurements(self) -> Any:
        if self._last_result is None:
            raise BackendError("No simulation has been run yet.")
        return self._last_result.samples

    def metadata(self) -> dict[str, Any]:
        caps = self.capabilities()
        return {"name": caps.name, "version": caps.version}
