"""Scientific analysis and report generation for imported hardware results."""

from __future__ import annotations

import html
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal

from phobench.core.exceptions import ConfigurationError


@dataclass
class AnalysisResult:
    """Computed metrics and provenance from imported experimental results."""

    experiment_id: str
    benchmark_name: str
    shots: int
    metrics: dict[str, Any]
    metadata: dict[str, Any] = field(default_factory=dict)

    def export(
        self,
        format: Literal["html", "json", "markdown"] = "html",
        output_dir: str | Path = "./benchmark_report",
    ) -> Path:
        """Export analysis report to the requested format."""
        out_dir = Path(output_dir)
        out_dir.mkdir(parents=True, exist_ok=True)

        if format == "json":
            target = out_dir / "report.json"
            payload = {
                "experiment_id": self.experiment_id,
                "benchmark": self.benchmark_name,
                "shots": self.shots,
                "metrics": self.metrics,
                "metadata": self.metadata,
            }
            target.write_text(json.dumps(payload, indent=2), encoding="utf-8")
            return target

        if format == "markdown":
            target = out_dir / "report.md"
            lines = [
                f"# PhoBench-CV Report: {self.experiment_id}",
                "",
                f"- **Benchmark:** {self.benchmark_name}",
                f"- **Shots:** {self.shots}",
                "",
                "## Metrics",
                "",
            ]
            for key, val in self.metrics.items():
                lines.append(f"- **{key}:** `{val}`")
            target.write_text("\n".join(lines) + "\n", encoding="utf-8")
            return target

        if format == "html":
            target = out_dir / "report.html"
            rows = "".join(
                f"<tr><td>{html.escape(str(k))}</td><td>{html.escape(str(v))}</td></tr>"
                for k, v in self.metrics.items()
            )
            doc = (
                "<!DOCTYPE html><html><head><meta charset='utf-8'>"
                f"<title>PhoBench-CV Report: {html.escape(self.experiment_id)}</title>"
                "<style>body{font-family:sans-serif;margin:2rem;}table{border-collapse:collapse;}"
                "td,th{border:1px solid #ccc;padding:0.5rem 1rem;text-align:left;}</style></head>"
                f"<body><h1>PhoBench-CV Report: {html.escape(self.experiment_id)}</h1>"
                f"<p><strong>Benchmark:</strong> {html.escape(self.benchmark_name)} | "
                f"<strong>Shots:</strong> {self.shots}</p>"
                "<table><tr><th>Metric</th><th>Value</th></tr>"
                f"{rows}</table></body></html>"
            )
            target.write_text(doc, encoding="utf-8")
            return target

        raise ConfigurationError(f"Unsupported report format: {format!r}")
