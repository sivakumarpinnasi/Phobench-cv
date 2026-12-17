# PhoBench-CV

**An Open-Source, Hardware-Independent Python Framework for Quantum Benchmarking, Native Execution-Script Export, and Experimental Result Analysis**

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)

---

## Why PhoBench-CV Was Developed

Quantum computing researchers—especially in continuous-variable (CV) photonic quantum computing—face a recurring reproducibility and workflow problem:

1. **Fragmented workflows:** Benchmarks are often written as one-off scripts tied to a single simulator or hardware SDK.
2. **Inconsistent noise & metric definitions:** Different labs use different conventions for quadrature normalization, fidelity, trace distance, and total variation distance.
3. **Simulator vs. hardware confusion:** Many benchmarking tools embed their own simulators, blurring the line between simulated estimates and real quantum hardware measurements.

**PhoBench-CV solves this by separating experiment preparation and analysis from hardware execution:**

- **No internal simulator.**
- **No synthetic or fake hardware results.**
- **No mandatory cloud credentials to install or use the core library.**

> **PhoBench-CV prepares the experiments. Your quantum computer executes them. PhoBench-CV analyzes the real execution results.**

---

## Architecture & Workflow

```text
1. Select Benchmark        Benchmark.load("photonic_sampling" | "bell_sampling" | ...)
         │
2. Configure Experiment    Experiment(name=..., benchmark=..., shots=1000, seed=42)
         │
3. Export Native Script    experiment.export(target="ojanvu" | "strawberryfields" | ...)
         │                 ──► Generates run_experiment.py, manifest.json, config.yaml, README_RUN.md
         ▼
4. External Execution      You run run_experiment.py on your own QPU / QCS with your API key
         │                 ──► Produces results.json
         ▼
5. Import & Validate       results = experiment.import_results("results.json")
         │
6. Analyze & Report        analysis = results.analyze(metrics=[...])
                           analysis.export(format="html" | "json" | "markdown", output_dir=...)
```

---

## Installation

```bash
pip install phobench-cv
```

For local development and running the test suite:

```bash
git clone https://github.com/sivakumarpinnasi/Phobench-cv.git
cd Phobench-cv
pip install -e ".[dev]"
python -m pytest
```

---

## Supported Export Targets (Adapters)

| Target | SDK / Platform | Architecture | Supported Benchmarks |
|---|---|---|---|
| `ojanvu` | [Ojanvu Quantum Cloud](https://cloud.ojanvu.com) (`ojanvu`) | Gate-based / OpenQASM 2.0 | `bell_sampling` |
| `strawberryfields` | Xanadu Strawberry Fields (`strawberryfields`) | Photonic CV | `photonic_sampling`, `gaussian_squeezing`, `two_mode_interference`, `linear_interference` |
| `piquasso` | Piquasso (`piquasso`) | Photonic CV | `photonic_sampling`, `gaussian_squeezing`, `two_mode_interference`, `linear_interference` |
| `perceval` | Quandela Perceval (`perceval-quandela`) | Linear-optical DV | `linear_interference` |
| `qiskit` | IBM Quantum (`qiskit`, `qiskit-ibm-runtime`) | Gate-based | `bell_sampling` |
| `braket` | Amazon Braket (`amazon-braket-sdk`) | Gate-based | `bell_sampling` |

Incompatible benchmark/target combinations (for example, exporting a CV squeezing benchmark to `qiskit` or `perceval`) are **explicitly rejected** with `UnsupportedOperationError`—PhoBench-CV never silently approximates unsupported operations.

---

## Quick Start

### Example: Run on Ojanvu Quantum Cloud (`cloud.ojanvu.com`)

```python
from phobench import Benchmark, Experiment

# 1. Load a standardized benchmark
benchmark = Benchmark.load("bell_sampling")

# 2. Configure the experiment
experiment = Experiment(
    name="ojanvu_bell_verification",
    benchmark=benchmark,
    shots=1000,
    seed=42,
)

# 3. Export native execution script & manifest
experiment.export(target="ojanvu", output_dir="./ojanvu_experiment")
```

Run the exported script using your own API key:

```powershell
cd ojanvu_experiment
$env:OJANVU_API_KEY = "<YOUR_API_KEY>"
python run_experiment.py
```

Import the real hardware `results.json`, analyze, and generate a report:

```python
results = experiment.import_results("./ojanvu_experiment/results.json")
analysis = results.analyze(
    metrics=["success_probability", "total_variation_distance", "execution_time"]
)
analysis.export(format="html", output_dir="./benchmark_report")
```

---

## What Is Inside the Exported Folder?

When you call `experiment.export(target=..., output_dir=...)`, PhoBench-CV generates four files:

| File | Purpose |
|---|---|
| `run_experiment.py` | Standalone, human-readable Python script using the target SDK. Submits the circuit, measures wall-clock execution time, and writes `results.json`. |
| `manifest.json` | Machine-readable provenance record (`experiment_id`, `benchmark`, `target`, `shots`, `seed`, `parameters`, `phobench-cv` version). |
| `config.yaml` | Human-readable YAML configuration matching the manifest. |
| `README_RUN.md` | Exact SDK dependencies and command to execute `run_experiment.py`. |

---

## Core Modules

- `phobench.benchmarks` — Standardized `Benchmark` definitions (`native_cv` and `cross_platform`).
- `phobench.adapters` — `TargetAdapter` interface and native script generators (`ojanvu`, `strawberryfields`, `piquasso`, `perceval`, `qiskit`, `braket`).
- `phobench.core` — `Experiment`, `ExperimentConfiguration`, `ExperimentResult`, `Registry`, and structured exceptions.
- `phobench.importer` — `ImportedResults` for schema, ID, and shot validation of real hardware outputs.
- `phobench.analysis` — `AnalysisResult` and HTML / JSON / Markdown report exporters.
- `phobench.states` — `GaussianState` representation and Robertson–Schrödinger uncertainty-relation validation (`V + iΩ/2 >= 0`).
- `phobench.noise` — Analytical `OpticalLossChannel`, `PNRDetectorEfficiency`, `SingleModeSqueezing`, and `NoisePipeline`.
- `phobench.metrics` — `pure_state_fidelity`, `density_matrix_fidelity`, `trace_distance`, and `total_variation_distance`.
- `phobench.cli` — Terminal commands (`phobench info`, `phobench backends`, `phobench validate`).

---

## Documentation

- [Complete End-to-End Guide](docs/PHOBENCH_CV_COMPLETE_GUIDE.md)
- [User & Developer Guide](docs/USER_GUIDE.md)
- [Research References](RESEARCH_REFERENCES.md)
- [Product Requirements Document (PRD) & Technical Requirements Specification (TRS)](docs/PRD.md)
- [Implementation Status](IMPLEMENTATION_STATUS.md)

## Research References

PhoBench-CV's validation and characterization modules are grounded in peer-reviewed quantum optics and benchmarking literature, including:

- **Mezher & Mansfield (2022):** *Assessing the quality of near-term photonic quantum devices* ([arXiv:2202.04735](https://arxiv.org/abs/2202.04735))
- **Correa Anguita et al. (2025):** *Experimental validation of boson sampling using detector binning* ([DOI:10.1088/2058-9565/adecbc](https://doi.org/10.1088/2058-9565/adecbc))
- **Binned-detector probability distributions for GBS validation (2025):** ([DOI:10.1103/jqvf-pm1r](https://doi.org/10.1103/jqvf-pm1r))
- **Gandhari et al. (2024):** *Precision Bounds on CV State Tomography Using Classical Shadows* ([DOI:10.1103/PRXQuantum.5.010346](https://doi.org/10.1103/PRXQuantum.5.010346))
- **Learning quantum states of continuous-variable systems (2025):** *Nature Physics* ([Link](https://www.nature.com/articles/s41567-025-03086-2))

See [RESEARCH_REFERENCES.md](RESEARCH_REFERENCES.md) for the full list.

## Attribution

- **Developed by:** Pinnasi Sivakumar (Quantum Application and Algorithm Developer)
- **Organization:** OJANVU Quantum Labs (developed with the support of OJANVU Quantum Labs)

## License

This project is licensed under the Apache License 2.0 — see the [LICENSE](LICENSE) file for details.
