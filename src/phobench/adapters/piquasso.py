"""Piquasso native script-generation adapter."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from phobench.adapters.base import AdapterCapabilities, TargetAdapter
from phobench.core.exceptions import UnsupportedOperationError

if TYPE_CHECKING:
    from phobench.benchmarks import Benchmark


class PiquassoAdapter(TargetAdapter):
    """Generates standalone Piquasso execution scripts for external execution."""

    def capabilities(self) -> AdapterCapabilities:
        return AdapterCapabilities(
            name="piquasso",
            version="4.0+",
            supported_operations=("squeezing", "beamsplitter", "phase_shift", "displacement"),
            supported_measurements=("fock", "homodyne", "heterodyne"),
            dependencies=("piquasso>=4.0",),
            limitations=("Requires Piquasso installed in the execution environment.",),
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
        return f'''"""Auto-generated PhoBench-CV execution script for Piquasso.

Experiment ID: {experiment_id}
Benchmark:     {benchmark.name} (v{benchmark.version})
"""

import json
import time
from collections import Counter
import piquasso as pq

with pq.Program() as program:
    pq.Q(0) | pq.Squeezing(r={r})
    if {benchmark.modes} > 1:
        pq.Q(0, 1) | pq.Beamsplitter(theta={theta})
    pq.Q(all) | pq.ParticleNumberMeasurement()

simulator = pq.PureFockSimulator(d={benchmark.modes}, config=pq.Config(cutoff={cutoff}, seed_sequence={seed}))

t0 = time.perf_counter()
result = simulator.execute(program, shots={shots})
elapsed = time.perf_counter() - t0

counts = Counter(",".join(map(str, row)) for row in result.samples)
output = {{
    "experiment_id": "{experiment_id}",
    "benchmark": "{benchmark.name}",
    "target": "piquasso",
    "shots": {shots},
    "seed": {seed},
    "execution_time_s": elapsed,
    "counts": dict(counts),
}}
with open("results.json", "w", encoding="utf-8") as f:
    json.dump(output, f, indent=2)
print("Saved results to results.json")
'''
