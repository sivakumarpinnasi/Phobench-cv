"""Ojanvu Quantum Cloud (cloud.ojanvu.com) native script-generation adapter."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from phobench.adapters.base import AdapterCapabilities, TargetAdapter
from phobench.core.exceptions import UnsupportedOperationError

if TYPE_CHECKING:
    from phobench.benchmarks import Benchmark


class OjanvuAdapter(TargetAdapter):
    """Generates standalone Ojanvu Quantum Cloud execution scripts using the `ojanvu` SDK."""

    def capabilities(self) -> AdapterCapabilities:
        return AdapterCapabilities(
            name="ojanvu",
            version="1.0+",
            supported_operations=("hadamard", "cnot", "rz"),
            supported_measurements=("computational_basis",),
            dependencies=("ojanvu",),
            limitations=(
                "Requires OJANVU_API_KEY environment variable for cloud.ojanvu.com execution.",
            ),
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
        n = benchmark.modes
        cnot_line = "cx q[0], q[1];\n" if n > 1 else ""
        return f'''"""Auto-generated PhoBench-CV execution script for Ojanvu Quantum Cloud.

Experiment ID: {experiment_id}
Benchmark:     {benchmark.name} (v{benchmark.version})
Set OJANVU_API_KEY in your environment before running.
"""

import json
import os
import time
from ojanvu import Client

api_key = os.environ["OJANVU_API_KEY"]
api_url = os.environ.get("OJANVU_API_URL", "https://api.ojanvu.com")
client = Client(api_key=api_key, api_url=api_url)

circuit_qasm = """OPENQASM 2.0;
include "qelib1.inc";
qreg q[{n}];
creg c[{n}];
h q[0];
{cnot_line}measure q -> c;
"""

t0 = time.perf_counter()
job = client.run(circuit=circuit_qasm, shots={shots}, name="{experiment_id}")
result = job.result(timeout_sec=60)
elapsed = time.perf_counter() - t0

output = {{
    "experiment_id": "{experiment_id}",
    "benchmark": "{benchmark.name}",
    "target": "ojanvu",
    "job_id": str(job.id),
    "shots": {shots},
    "seed": {seed},
    "execution_time_s": elapsed,
    "counts": dict(result.counts),
}}
with open("results.json", "w", encoding="utf-8") as f:
    json.dump(output, f, indent=2)
print(f"Saved Ojanvu Quantum Cloud results (job {{job.id}}) to results.json")
'''
