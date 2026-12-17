"""Core experiment configuration, registry, and result models."""

from phobench.core.configuration import ExperimentConfiguration
from phobench.core.exceptions import (
    BackendError,
    ConfigurationError,
    MemoryLimitError,
    PhoBenchError,
    PhysicsValidationError,
    RegistryError,
    UnsupportedOperationError,
)
from phobench.core.experiment import Experiment
from phobench.core.registry import Registry
from phobench.core.results import BackendInfo, ExperimentResult, FrameworkInfo

__all__ = [
    "BackendError",
    "BackendInfo",
    "ConfigurationError",
    "Experiment",
    "ExperimentConfiguration",
    "ExperimentResult",
    "FrameworkInfo",
    "MemoryLimitError",
    "PhoBenchError",
    "PhysicsValidationError",
    "Registry",
    "RegistryError",
    "UnsupportedOperationError",
]
