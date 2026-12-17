"""End-to-end workflow tests: Benchmark -> Export -> Import -> Analyze -> Report."""

import json
import math
from pathlib import Path

from phobench import Benchmark, Experiment


def test_full_export_import_analyze_workflow(tmp_path: Path) -> None:
    benchmark = Benchmark.load("photonic_sampling")
    experiment = Experiment(
        name="photonic_sampling_benchmark",
        benchmark=benchmark,
        shots=1000,
        seed=42,
    )

    exp_dir = tmp_path / "quantum_experiment"
    experiment.export(target="strawberryfields", output_dir=exp_dir)

    assert (exp_dir / "run_experiment.py").exists()
    assert (exp_dir / "manifest.json").exists()
    assert (exp_dir / "config.yaml").exists()
    assert (exp_dir / "README_RUN.md").exists()

    # External hardware execution produces results.json
    results_file = exp_dir / "results.json"
    results_file.write_text(
        json.dumps(
            {
                "experiment_id": experiment.experiment_id,
                "benchmark": "photonic_sampling",
                "target": "strawberryfields",
                "shots": 1000,
                "execution_time_s": 0.42,
                "counts": {"0,0": 786, "1,1": 165, "2,2": 49},
            }
        ),
        encoding="utf-8",
    )

    imported = experiment.import_results(results_file)
    analysis = imported.analyze(
        metrics=["success_probability", "total_variation_distance", "execution_time"]
    )
    assert math.isclose(analysis.metrics["success_probability"], 0.786, abs_tol=1e-9)
    assert math.isclose(analysis.metrics["total_variation_distance"], 0.0, abs_tol=1e-9)
    assert math.isclose(analysis.metrics["execution_time"], 0.42, abs_tol=1e-9)

    report_dir = tmp_path / "benchmark_report"
    html_path = analysis.export(format="html", output_dir=report_dir)
    json_path = analysis.export(format="json", output_dir=report_dir)
    md_path = analysis.export(format="markdown", output_dir=report_dir)

    assert html_path.exists()
    assert json_path.exists()
    assert md_path.exists()
