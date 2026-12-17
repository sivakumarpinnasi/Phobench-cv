"""Structured exceptions for PhoBench-CV."""


class PhoBenchError(Exception):
    """Base exception for all PhoBench-CV errors."""


class ConfigurationError(PhoBenchError):
    """Raised when an experiment or component configuration is invalid."""


class RegistryError(PhoBenchError):
    """Raised on registry lookup or duplicate registration errors."""


class BackendError(PhoBenchError):
    """Raised when a simulation backend fails or is unavailable."""


class UnsupportedOperationError(BackendError):
    """Raised when a backend does not support a requested operation or model."""


class PhysicsValidationError(PhoBenchError):
    """Raised when a quantum state or transformation violates physicality."""


class MemoryLimitError(PhoBenchError):
    """Raised when a state allocation exceeds configured memory safety limits."""
