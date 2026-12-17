"""Experiment configuration schema and safe YAML/JSON loading."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Literal

import yaml
from pydantic import BaseModel, Field, field_validator

from phobench.core.exceptions import ConfigurationError


class ExperimentMeta(BaseModel):
    """Identifying metadata for an experiment."""

    id: str = Field(..., min_length=1)
    name: str = Field(..., min_length=1)
    description: str = ""


class CircuitConfig(BaseModel):
    """Circuit selection and parameter configuration."""

    name: str = Field(..., min_length=1)
    version: str = "1.0"
    parameters: dict[str, Any] = Field(default_factory=dict)


class BackendConfig(BaseModel):
    """Simulation backend selection and settings."""

    name: str = Field(..., min_length=1)
    configuration: dict[str, Any] = Field(default_factory=dict)


class NoiseChannelConfig(BaseModel):
    """Single noise channel specification."""

    type: str = Field(..., min_length=1)
    transmissivity: float | None = Field(default=None, ge=0.0, le=1.0)
    efficiency: float | None = Field(default=None, ge=0.0, le=1.0)
    parameters: dict[str, Any] = Field(default_factory=dict)


class NoiseConfig(BaseModel):
    """Ordered sequence of noise channels."""

    channels: list[NoiseChannelConfig] = Field(default_factory=list)


class MeasurementConfig(BaseModel):
    """Measurement model and sampling settings."""

    type: str = Field(default="fock", min_length=1)
    shots: int = Field(default=1000, ge=1)


class ExecutionConfig(BaseModel):
    """Execution control and reproducibility settings."""

    seed: int = Field(default=42, ge=0)
    repetitions: int = Field(default=1, ge=1)


class AnalysisConfig(BaseModel):
    """Metrics to compute on experiment outputs."""

    metrics: list[str] = Field(default_factory=list)


class OutputConfig(BaseModel):
    """Report output directory and formats."""

    directory: str = "./results"
    formats: list[Literal["json", "csv", "markdown", "png", "pdf"]] = Field(
        default_factory=lambda: ["json"]
    )


class ExperimentConfiguration(BaseModel):
    """Top-level validated experiment configuration."""

    schema_version: str = "1.0"
    experiment: ExperimentMeta
    circuit: CircuitConfig
    backend: BackendConfig
    noise: NoiseConfig = Field(default_factory=NoiseConfig)
    measurement: MeasurementConfig = Field(default_factory=MeasurementConfig)
    execution: ExecutionConfig = Field(default_factory=ExecutionConfig)
    analysis: AnalysisConfig = Field(default_factory=AnalysisConfig)
    output: OutputConfig = Field(default_factory=OutputConfig)

    @field_validator("schema_version")
    @classmethod
    def _validate_schema_version(cls, value: str) -> str:
        if value != "1.0":
            raise ValueError(f"Unsupported schema_version: {value!r}")
        return value

    @classmethod
    def from_yaml(cls, path: str | Path) -> ExperimentConfiguration:
        """Load and validate an experiment configuration from a YAML file safely."""
        file_path = Path(path)
        if not file_path.exists():
            raise ConfigurationError(f"Configuration file not found: {file_path}")
        try:
            raw = yaml.safe_load(file_path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            raise ConfigurationError(f"Invalid YAML in {file_path}: {exc}") from exc
        if not isinstance(raw, dict):
            raise ConfigurationError(f"Configuration root must be a mapping in {file_path}")
        try:
            return cls.model_validate(raw)
        except Exception as exc:
            raise ConfigurationError(f"Invalid configuration in {file_path}: {exc}") from exc

    def to_json(self) -> str:
        """Serialize configuration to a JSON string."""
        return self.model_dump_json(indent=2)
