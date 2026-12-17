"""Unit tests for phobench.core."""

import json
import math
from pathlib import Path

import pytest

from phobench.core import (
    BackendInfo,
    ConfigurationError,
    Experiment,
    ExperimentConfiguration,
    ExperimentResult,
    Registry,
    RegistryError,
)


def test_configuration_roundtrip(tmp_path: Path) -> None:
    yaml_file = tmp_path / "exp.yaml"
    yaml_file.write_text(
        """
schema_version: "1.0"
experiment:
  id: "loss-001"
  name: "Loss Sensitivity"
circuit:
  name: "two_mode_interference"
  parameters:
    modes: 2
backend:
  name: "strawberryfields"
  configuration:
    engine: "fock"
    cutoff: 10
noise:
  channels:
    - type: "optical_loss"
      transmissivity: 0.95
""",
        encoding="utf-8",
    )
    cfg = ExperimentConfiguration.from_yaml(yaml_file)
    assert cfg.experiment.id == "loss-001"
    assert cfg.noise.channels[0].transmissivity == 0.95
    parsed = json.loads(cfg.to_json())
    assert parsed["circuit"]["name"] == "two_mode_interference"


def test_configuration_rejects_invalid_transmissivity(tmp_path: Path) -> None:
    yaml_file = tmp_path / "bad.yaml"
    yaml_file.write_text(
        """
schema_version: "1.0"
experiment:
  id: "bad-001"
  name: "Bad"
circuit:
  name: "vacuum"
backend:
  name: "strawberryfields"
noise:
  channels:
    - type: "optical_loss"
      transmissivity: 1.5
""",
        encoding="utf-8",
    )
    with pytest.raises(ConfigurationError):
        ExperimentConfiguration.from_yaml(yaml_file)


def test_registry_duplicate_and_lookup() -> None:
    reg: Registry[str] = Registry("circuit")
    reg.register("vacuum", "VacuumCircuit")
    assert "vacuum" in reg
    assert reg.get("vacuum") == "VacuumCircuit"
    assert reg.list() == ["vacuum"]

    with pytest.raises(RegistryError):
        reg.register("vacuum", "Other")

    reg.register("vacuum", "Updated", overwrite=True)
    assert reg.get("vacuum") == "Updated"

    with pytest.raises(RegistryError):
        reg.get("missing")


def test_result_rejects_nan_in_json() -> None:
    res = ExperimentResult(
        experiment_id="exp-1",
        execution_id=Experiment.new_execution_id(),
        backend=BackendInfo(name="strawberryfields", version="0.23.0"),
        metrics={"fidelity": math.nan},
    )
    with pytest.raises(ValueError):
        res.to_json()


def test_execution_ids_are_unique() -> None:
    assert Experiment.new_execution_id() != Experiment.new_execution_id()
