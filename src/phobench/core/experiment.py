"""Experiment definition, native script export, and result import."""

from __future__ import annotations

import json
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Any

import yaml

from phobench.adapters import get_adapter
from phobench.importer import ImportedResults
from phobench.version import __package_name__, __version__

if TYPE_CHECKING:
    from phobench.benchmarks import Benchmark


@dataclass
class Experiment:
    """Hardware-independent experiment definition."""

    name: str
    benchmark: Benchmark
    shots: int = 10000
    seed: int = 42
    parameters: dict[str, Any] = field(default_factory=dict)
    experiment_id: str = field(default_factory=lambda: str(uuid.uuid4()))

    @staticmethod
    def new_execution_id() -> str:
        """Generate a unique execution identifier."""
        return str(uuid.uuid4())

    def export(self, target: str, output_dir: str | Path) -> Path:
        """Export native execution script, config, and manifest for external hardware."""
        adapter = get_adapter(target)
        adapter.validate_compatibility(self.benchmark)

        out_path = Path(output_dir)
        out_path.mkdir(parents=True, exist_ok=True)

        merged_params = {**self.benchmark.default_parameters, **self.parameters}
        script_text = adapter.generate_script(
            benchmark=self.benchmark,
            experiment_id=self.experiment_id,
            shots=self.shots,
            seed=self.seed,
            parameters=merged_params,
        )
        (out_path / "run_experiment.py").write_text(script_text, encoding="utf-8")

        manifest = {
            "schema_version": "1.0",
            "framework": {"name": __package_name__, "version": __version__},
            "experiment_id": self.experiment_id,
            "experiment_name": self.name,
            "benchmark": {"name": self.benchmark.name, "version": self.benchmark.version},
            "target": target,
            "shots": self.shots,
            "seed": self.seed,
            "parameters": merged_params,
        }
        (out_path / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        (out_path / "config.yaml").write_text(yaml.safe_dump(manifest, sort_keys=False), encoding="utf-8")

        caps = adapter.capabilities()
        readme = (
            f"# {self.name}\n\n"
            f"- **Experiment ID:** `{self.experiment_id}`\n"
            f"- **Target SDK:** `{caps.name}` ({caps.version})\n"
            f"- **Dependencies:** {', '.join(caps.dependencies)}\n\n"
            "## Run\n\n```bash\npython run_experiment.py\n```\n"
        )
        (out_path / "README_RUN.md").write_text(readme, encoding="utf-8")
        return out_path

    def import_results(self, path: str | Path) -> ImportedResults:
        """Import and validate actual execution results from external hardware."""
        return ImportedResults.from_json(
            path=path,
            benchmark=self.benchmark,
            expected_experiment_id=self.experiment_id,
        )
