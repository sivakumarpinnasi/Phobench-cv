"""Typed experiment result schema and strict JSON serialization."""

from __future__ import annotations

import json
import math
from typing import Any, Literal

from pydantic import BaseModel, Field

from phobench.version import __package_name__, __version__


class FrameworkInfo(BaseModel):
    """Framework identification."""

    name: str = __package_name__
    version: str = __version__


class BackendInfo(BaseModel):
    """Backend identification."""

    name: str
    version: str


class ExperimentResult(BaseModel):
    """Structured, schema-validated experiment result."""

    schema_version: str = "1.0"
    experiment_id: str
    execution_id: str
    status: Literal["completed", "failed"] = "completed"
    framework: FrameworkInfo = Field(default_factory=FrameworkInfo)
    backend: BackendInfo
    configuration: dict[str, Any] = Field(default_factory=dict)
    metrics: dict[str, Any] = Field(default_factory=dict)
    statistics: dict[str, Any] = Field(default_factory=dict)
    resource_usage: dict[str, Any] = Field(default_factory=dict)
    warnings: list[str] = Field(default_factory=list)
    reproducibility: dict[str, Any] = Field(default_factory=dict)

    def to_json(self) -> str:
        """Serialize result to strict standard JSON (disallowing NaN/Infinity)."""
        payload = self.model_dump()
        _assert_finite(payload)
        return json.dumps(payload, indent=2, allow_nan=False)


def _assert_finite(obj: Any) -> None:
    """Recursively ensure no NaN or Inf floats are emitted to JSON."""
    if isinstance(obj, float) and not math.isfinite(obj):
        raise ValueError(f"Non-finite float {obj!r} cannot be serialized to standard JSON.")
    if isinstance(obj, dict):
        for value in obj.values():
            _assert_finite(value)
    elif isinstance(obj, list):
        for item in obj:
            _assert_finite(item)
