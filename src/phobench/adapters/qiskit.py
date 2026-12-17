"""Qiskit (IBM Quantum) native script-generation adapter."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from phobench.adapters.base import AdapterCapabilities, TargetAdapter
from phobench.core.exceptions import UnsupportedOperationError

if TYPE_CHECKING:
    from phobench.benchmarks import Benchmark


class QiskitAdapter(TargetAdapter):
    """Generates standalone Qiskit execution scripts for IBM Quantum hardware."""

    def capabilities(self) -> AdapterCapabilities:
        return AdapterCapabilities(
            name="qiskit",
            version="1.0+",
            supported_operations=("hadamard", "cnot", "rz"),
            supported_measurements=("computational_basis",),
            dependencies=("qiskit>=1.0", "qiskit-ibm-runtime>=0.20"),
            limitations=("Gate-based qubit architecture; CV photonic operations are not supported.",),
        )

    def validate_compatibility(self, benchmark: Benchmark) -> None:
        caps = self.capabilities()
        for op in benchmark.operations:
            if op not in caps.supported_operations:
                raise UnsupportedOperationError(
                    f"Operation {op!r} is not supported by target {caps.name!r}."
                )
        if benchmark.measurement not in caps.supported_measurements:
            raise UnsupportedOperationError(
                f"Measurement {benchmark.measurement!r} is not supported by target {caps.name!r}."
            )

    def generate_script(
        self,
        benchmark: Benchmark,
        experiment_id: str,
        shots: int,
        seed: int,
        parameters: dict[str, Any],
    ) -> str:
        return f'''"""Auto-generated PhoBench-CV execution script for Qiskit / IBM Quantum.

Experiment ID: {experiment_id}
Benchmark:     {benchmark.name} (v{benchmark.version})
"""

import json
import time
from qiskit import QuantumCircuit
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler

qc = QuantumCircuit({benchmark.modes})
qc.h(0)
if {benchmark.modes} > 1:
    qc.cx(0, 1)
qc.measure_all()

# Uses your saved IBM Quantum account (QiskitRuntimeService.save_account(...))
service = QiskitRuntimeService()
backend = service.least_busy(operational=True, simulator=False)
sampler = Sampler(mode=backend)

t0 = time.perf_counter()
job = sampler.run([qc], shots={shots})
result = job.result()
elapsed = time.perf_counter() - t0

counts = result[0].data.meas.get_counts()
output = {{
    "experiment_id": "{experiment_id}",
    "benchmark": "{benchmark.name}",
    "target": "qiskit",
    "shots": {shots},
    "seed": {seed},
    "execution_time_s": elapsed,
    "counts": counts,
}}
with open("results.json", "w", encoding="utf-8") as f:
    json.dump(output, f, indent=2)
print("Saved results to results.json")
'''
