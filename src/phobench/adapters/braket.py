"""Amazon Braket native script-generation adapter."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from phobench.adapters.base import AdapterCapabilities, TargetAdapter
from phobench.core.exceptions import UnsupportedOperationError

if TYPE_CHECKING:
    from phobench.benchmarks import Benchmark


class BraketAdapter(TargetAdapter):
    """Generates standalone Amazon Braket execution scripts for AWS QPU devices."""

    def capabilities(self) -> AdapterCapabilities:
        return AdapterCapabilities(
            name="braket",
            version="1.70+",
            supported_operations=("hadamard", "cnot", "rz"),
            supported_measurements=("computational_basis",),
            dependencies=("amazon-braket-sdk>=1.70",),
            limitations=("Requires configured AWS credentials and Braket device ARN.",),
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
        return f'''"""Auto-generated PhoBench-CV execution script for Amazon Braket.

Experiment ID: {experiment_id}
Benchmark:     {benchmark.name} (v{benchmark.version})
"""

import json
import os
import time
from braket.aws import AwsDevice
from braket.circuits import Circuit

circ = Circuit().h(0)
if {benchmark.modes} > 1:
    circ.cnot(0, 1)

device_arn = os.environ.get("BRAKET_DEVICE_ARN", "arn:aws:braket:::device/quantum-simulator/amazon/sv1")
device = AwsDevice(device_arn)

t0 = time.perf_counter()
task = device.run(circ, shots={shots})
result = task.result()
elapsed = time.perf_counter() - t0

counts = dict(result.measurement_counts)
output = {{
    "experiment_id": "{experiment_id}",
    "benchmark": "{benchmark.name}",
    "target": "braket",
    "shots": {shots},
    "seed": {seed},
    "execution_time_s": elapsed,
    "counts": counts,
}}
with open("results.json", "w", encoding="utf-8") as f:
    json.dump(output, f, indent=2)
print("Saved results to results.json")
'''
