"""Tests for all universal export adapters and compatibility checks."""

from pathlib import Path

import pytest

from phobench import Benchmark, Experiment
from phobench.adapters import list_adapters
from phobench.core.exceptions import UnsupportedOperationError


def test_all_adapters_registered() -> None:
    assert list_adapters() == [
        "braket",
        "ojanvu",
        "perceval",
        "piquasso",
        "qiskit",
        "strawberryfields",
    ]


@pytest.mark.parametrize(
    ("target", "benchmark_name", "expected_import"),
    [
        ("strawberryfields", "photonic_sampling", "import strawberryfields as sf"),
        ("piquasso", "photonic_sampling", "import piquasso as pq"),
        ("perceval", "linear_interference", "import perceval as pcvl"),
        ("qiskit", "bell_sampling", "from qiskit import QuantumCircuit"),
        ("braket", "bell_sampling", "from braket.aws import AwsDevice"),
        ("ojanvu", "bell_sampling", "from ojanvu import Client"),
        ("ojanvu", "ghz_sampling", "from ojanvu import Client"),
        ("perceval", "hong_ou_mandel", "import perceval as pcvl"),
        ("strawberryfields", "coherent_displacement", "import strawberryfields as sf"),
        ("piquasso", "cat_state_prep", "import piquasso as pq"),
    ],
)
def test_adapter_export_generates_valid_python(
    tmp_path: Path, target: str, benchmark_name: str, expected_import: str
) -> None:
    bm = Benchmark.load(benchmark_name)
    exp = Experiment(name=f"test_{target}", benchmark=bm, shots=500, seed=7)
    out = exp.export(target=target, output_dir=tmp_path / target)
    script = (out / "run_experiment.py").read_text(encoding="utf-8")
    assert expected_import in script
    compile(script, str(out / "run_experiment.py"), "exec")


def test_incompatible_architecture_rejected(tmp_path: Path) -> None:
    cv_bm = Benchmark.load("photonic_sampling")
    exp = Experiment(name="bad_cross", benchmark=cv_bm, shots=100)
    with pytest.raises(UnsupportedOperationError):
        exp.export(target="qiskit", output_dir=tmp_path / "qiskit_bad")
    with pytest.raises(UnsupportedOperationError):
        exp.export(target="perceval", output_dir=tmp_path / "perceval_bad")
