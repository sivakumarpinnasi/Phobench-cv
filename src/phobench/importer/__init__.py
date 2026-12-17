"""Experimental result importer and validation."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Any

import numpy as np

from phobench.analysis import AnalysisResult
from phobench.core.exceptions import ConfigurationError
from phobench.metrics.distributions import total_variation_distance

if TYPE_CHECKING:
    from phobench.benchmarks import Benchmark


@dataclass
class ImportedResults:
    """Validated experimental results imported from external hardware/SDK execution."""

    experiment_id: str
    benchmark: Benchmark
    shots: int
    counts: dict[str, int]
    execution_time_s: float | None
    raw_payload: dict[str, Any]

    @classmethod
    def from_json(
        cls,
        path: str | Path,
        benchmark: Benchmark,
        expected_experiment_id: str | None = None,
    ) -> ImportedResults:
        """Load and validate an external results.json file."""
        file_path = Path(path)
        if not file_path.exists():
            raise ConfigurationError(f"Results file not found: {file_path}")
        try:
            raw = json.loads(file_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ConfigurationError(f"Invalid JSON in {file_path}: {exc}") from exc

        if not isinstance(raw, dict) or "counts" not in raw or "shots" not in raw:
            raise ConfigurationError("Results JSON must contain 'shots' and 'counts'.")

        exp_id = str(raw.get("experiment_id", ""))
        if expected_experiment_id and exp_id and exp_id != expected_experiment_id:
            raise ConfigurationError(
                f"Experiment ID mismatch: expected {expected_experiment_id!r}, got {exp_id!r}"
            )

        shots = int(raw["shots"])
        if shots < 1:
            raise ConfigurationError(f"shots must be >= 1, got {shots}")

        counts = {str(k): int(v) for k, v in raw["counts"].items()}
        if any(v < 0 for v in counts.values()):
            raise ConfigurationError("counts must be non-negative.")

        exec_time = raw.get("execution_time_s")
        return cls(
            experiment_id=exp_id or (expected_experiment_id or "unknown"),
            benchmark=benchmark,
            shots=shots,
            counts=counts,
            execution_time_s=float(exec_time) if exec_time is not None else None,
            raw_payload=raw,
        )

    def analyze(self, metrics: list[str] | None = None) -> AnalysisResult:
        """Compute requested metrics justified by the imported measurement data."""
        requested = metrics or ["success_probability", "execution_time"]
        total_counts = sum(self.counts.values())
        if total_counts == 0:
            raise ConfigurationError("Cannot analyze results with zero total counts.")

        computed: dict[str, Any] = {}
        for metric in requested:
            if metric == "execution_time":
                computed["execution_time"] = self.execution_time_s
            elif metric == "success_probability":
                # Probability of the most likely or target outcome ("0,0" vacuum/ground or max count)
                target_key = "0,0" if "0,0" in self.counts else max(self.counts, key=self.counts.__getitem__)
                computed["success_probability"] = self.counts[target_key] / total_counts
            elif metric == "total_variation_distance":
                ref = self.benchmark.reference_distribution
                if ref is None:
                    raise ConfigurationError(
                        f"Benchmark {self.benchmark.name!r} has no reference_distribution for TVD."
                    )
                keys = sorted(set(self.counts) | set(ref))
                p = np.array([self.counts.get(k, 0) / total_counts for k in keys], dtype=np.float64)
                q_raw = np.array([ref.get(k, 0.0) for k in keys], dtype=np.float64)
                q = q_raw / np.sum(q_raw)
                computed["total_variation_distance"] = total_variation_distance(p, q)
            else:
                raise ConfigurationError(f"Unsupported or unjustified metric: {metric!r}")

        return AnalysisResult(
            experiment_id=self.experiment_id,
            benchmark_name=self.benchmark.name,
            shots=self.shots,
            metrics=computed,
            metadata={"target": self.raw_payload.get("target", "unknown")},
        )
