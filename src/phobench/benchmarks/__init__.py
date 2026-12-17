"""Standardized quantum benchmark definitions."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

from phobench.core.exceptions import RegistryError


@dataclass(frozen=True)
class Benchmark:
    """Standardized benchmark specification."""

    name: str
    version: str
    architecture: Literal["native_cv", "cross_platform"]
    modes: int
    description: str
    operations: tuple[str, ...]
    measurement: str
    default_parameters: dict[str, Any] = field(default_factory=dict)
    reference_distribution: dict[str, float] | None = None
    physical_architecture: Literal["photonic", "superconducting", "trapped_ion", "universal"] = "photonic"
    quantum_representation: Literal["gaussian_cv", "fock", "qubit"] = "fock"
    experimental_task: Literal["sampling", "characterization", "state_preparation", "channel_validation"] = "sampling"

    @classmethod
    def load(cls, name: str) -> Benchmark:
        """Load a built-in benchmark by name."""
        if name not in _BUILTIN_BENCHMARKS:
            available = ", ".join(sorted(_BUILTIN_BENCHMARKS))
            raise RegistryError(f"Unknown benchmark {name!r}. Available: {available}")
        return _BUILTIN_BENCHMARKS[name]

    @classmethod
    def list_available(cls) -> list[str]:
        """Return sorted list of built-in benchmark names."""
        return sorted(_BUILTIN_BENCHMARKS)


_BUILTIN_BENCHMARKS: dict[str, Benchmark] = {
    "photonic_sampling": Benchmark(
        name="photonic_sampling",
        version="1.0",
        architecture="native_cv",
        modes=2,
        description="Two-mode squeezed-state photonic sampling with PNR/Fock measurement.",
        operations=("squeezing", "beamsplitter"),
        measurement="fock",
        default_parameters={"squeezing_r": 0.5, "theta": 0.7853981633974483, "cutoff": 10},
        reference_distribution={"0,0": 0.786, "1,1": 0.165, "2,2": 0.049},
    ),
    "gaussian_squeezing": Benchmark(
        name="gaussian_squeezing",
        version="1.0",
        architecture="native_cv",
        modes=1,
        description="Single-mode squeezed vacuum preparation and homodyne quadrature measurement.",
        operations=("squeezing",),
        measurement="homodyne",
        default_parameters={"squeezing_r": 0.6, "phase": 0.0},
    ),
    "two_mode_interference": Benchmark(
        name="two_mode_interference",
        version="1.0",
        architecture="native_cv",
        modes=2,
        description="Two-mode interferometer with configurable phase shift and beam splitter.",
        operations=("squeezing", "phase_shift", "beamsplitter"),
        measurement="fock",
        default_parameters={"squeezing_r": 0.4, "phase": 1.5707963267948966, "cutoff": 10},
    ),
    "linear_interference": Benchmark(
        name="linear_interference",
        version="1.0",
        architecture="native_cv",
        modes=2,
        description="Linear-optical two-mode beam splitter interference with Fock measurement.",
        operations=("beamsplitter",),
        measurement="fock",
        default_parameters={"theta": 0.7853981633974483},
    ),
    "bell_sampling": Benchmark(
        name="bell_sampling",
        version="1.0",
        architecture="cross_platform",
        modes=2,
        description="Two-qubit Bell-state preparation and computational-basis sampling.",
        operations=("hadamard", "cnot"),
        measurement="computational_basis",
        reference_distribution={"00": 0.5, "11": 0.5},
    ),
    "ghz_sampling": Benchmark(
        name="ghz_sampling",
        version="1.0",
        architecture="cross_platform",
        modes=3,
        description="Three-qubit GHZ state preparation and computational-basis sampling.",
        operations=("hadamard", "cnot"),
        measurement="computational_basis",
        reference_distribution={"000": 0.5, "111": 0.5},
    ),
    "hong_ou_mandel": Benchmark(
        name="hong_ou_mandel",
        version="1.0",
        architecture="native_cv",
        modes=2,
        description="Hong-Ou-Mandel two-photon interference on a 50:50 beam splitter.",
        operations=("beamsplitter",),
        measurement="fock",
        default_parameters={"theta": 0.7853981633974483},
        reference_distribution={"2,0": 0.5, "0,2": 0.5},
    ),
    "coherent_displacement": Benchmark(
        name="coherent_displacement",
        version="1.0",
        architecture="native_cv",
        modes=1,
        description="Single-mode coherent state displacement with homodyne quadrature measurement.",
        operations=("displacement",),
        measurement="homodyne",
        default_parameters={"alpha": 1.0, "phase": 0.0},
    ),
    "cat_state_prep": Benchmark(
        name="cat_state_prep",
        version="1.0",
        architecture="native_cv",
        modes=1,
        description="Squeezed displaced state preparation with Fock photon-number measurement.",
        operations=("squeezing", "displacement"),
        measurement="fock",
        default_parameters={"squeezing_r": 0.5, "alpha": 1.0, "cutoff": 12},
    ),
}
