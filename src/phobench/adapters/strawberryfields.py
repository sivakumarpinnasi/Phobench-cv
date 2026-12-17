"""Strawberry Fields native script-generation adapter."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from phobench.adapters.base import AdapterCapabilities, TargetAdapter
from phobench.core.exceptions import UnsupportedOperationError

if TYPE_CHECKING:
    from phobench.benchmarks import Benchmark


class StrawberryFieldsAdapter(TargetAdapter):
    """Generates standalone Strawberry Fields execution scripts for external execution."""

    def capabilities(self) -> AdapterCapabilities:
        return AdapterCapabilities(
            name="strawberryfields",
            version="0.23+",
            supported_operations=("squeezing", "beamsplitter", "phase_shift", "displacement"),
            supported_measurements=("fock", "homodyne", "heterodyne"),
            dependencies=("strawberryfields>=0.23",),
            limitations=("Requires user-managed Strawberry Fields or Xanadu Cloud credentials.",),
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
        r = parameters.get("squeezing_r", 0.5)
        theta = parameters.get("theta", 0.7853981633974483)
        cutoff = parameters.get("cutoff", 10)
        return f'''"""Auto-generated PhoBench-CV execution script for Strawberry Fields.

Experiment ID: {experiment_id}
Benchmark:     {benchmark.name} (v{benchmark.version})
Execute this script in your own Strawberry Fields / Xanadu Cloud environment.
"""

import json
import time
from collections import Counter
import strawberryfields as sf
from strawberryfields import ops

prog = sf.Program({benchmark.modes})
with prog.context as q:
    ops.Sgate({r}) | q[0]
    if {benchmark.modes} > 1:
        ops.BSgate({theta}, 0.0) | (q[0], q[1])
    ops.MeasureFock() | q

# Replace "fock" with your hardware/cloud target engine (e.g., RemoteEngine)
eng = sf.Engine("fock", backend_options={{"cutoff_dim": {cutoff}}})

t0 = time.perf_counter()
result = eng.run(prog, shots={shots})
elapsed = time.perf_counter() - t0

counts = Counter(",".join(map(str, row)) for row in result.samples)
output = {{
    "experiment_id": "{experiment_id}",
    "benchmark": "{benchmark.name}",
    "target": "strawberryfields",
    "shots": {shots},
    "seed": {seed},
    "execution_time_s": elapsed,
    "counts": dict(counts),
}}
with open("results.json", "w", encoding="utf-8") as f:
    json.dump(output, f, indent=2)
print("Saved hardware/execution results to results.json")
'''
