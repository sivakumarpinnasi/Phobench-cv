"""Perceval (Quandela) native script-generation adapter."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from phobench.adapters.base import AdapterCapabilities, TargetAdapter
from phobench.core.exceptions import UnsupportedOperationError

if TYPE_CHECKING:
    from phobench.benchmarks import Benchmark


class PercevalAdapter(TargetAdapter):
    """Generates standalone Perceval execution scripts for Quandela Cloud / local Perceval."""

    def capabilities(self) -> AdapterCapabilities:
        return AdapterCapabilities(
            name="perceval",
            version="0.11+",
            supported_operations=("beamsplitter", "phase_shift"),
            supported_measurements=("fock",),
            dependencies=("perceval-quandela>=0.11",),
            limitations=("Discrete-variable linear optics only; CV squeezing is not supported.",),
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
        theta = parameters.get("theta", 0.7853981633974483)
        return f'''"""Auto-generated PhoBench-CV execution script for Perceval (Quandela).

Experiment ID: {experiment_id}
Benchmark:     {benchmark.name} (v{benchmark.version})
"""

import json
import time
import perceval as pcvl

circuit = pcvl.Circuit({benchmark.modes})
if {benchmark.modes} > 1:
    circuit.add((0, 1), pcvl.BS(theta={theta}))

# Replace "SLOS" with pcvl.RemoteProcessor("<qpu>", "<token>") for Quandela Cloud
proc = pcvl.Processor("SLOS", circuit)
proc.with_input(pcvl.BasicState([1] + [0] * ({benchmark.modes} - 1)))

sampler = pcvl.algorithm.Sampler(proc)
t0 = time.perf_counter()
res = sampler.sample_count({shots})
elapsed = time.perf_counter() - t0

counts = {{",".join(map(str, state)): count for state, count in res["results"].items()}}
output = {{
    "experiment_id": "{experiment_id}",
    "benchmark": "{benchmark.name}",
    "target": "perceval",
    "shots": {shots},
    "seed": {seed},
    "execution_time_s": elapsed,
    "counts": counts,
}}
with open("results.json", "w", encoding="utf-8") as f:
    json.dump(output, f, indent=2)
print("Saved results to results.json")
'''
