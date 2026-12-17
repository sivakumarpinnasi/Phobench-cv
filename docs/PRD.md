# PHOBENCH-CV
## Product Requirements Document (PRD) & Technical Requirements Specification (TRS)

**Document Version:** 1.0  
**Date:** December 17, 2026  
**Project Type:** Open-Source Scientific Python Framework  
**Package Name:** `phobench-cv`  
**Python Import:** `phobench`  
**License:** Apache License 2.0  
**Development Model:** Research-driven, test-first, modular architecture  
**Initial Hardware Target:** CPU-only  
**Research Domain:** Continuous-Variable Photonic Quantum Computing  
**Lead Developer:** Pinnasi Sivakumar (Quantum Application and Algorithm Developer)  
**Organization:** OJANVU Quantum Labs  

---

# PART I — PRODUCT REQUIREMENTS DOCUMENT (PRD)

## 1. Executive Summary

PhoBench-CV is an open-source Python framework designed to standardize, execute, analyze and reproduce scientific benchmarks for continuous-variable (CV) photonic quantum computing systems.

The framework will allow researchers, academic laboratories, quantum software developers and quantum hardware organizations to evaluate the behavior of photonic quantum circuits under different physical conditions.

It will provide a unified environment for:

1. Photonic circuit benchmark definitions.
2. Continuous-variable quantum state analysis.
3. Physical noise modeling.
4. Optical loss and detector inefficiency experiments.
5. Squeezing and circuit sensitivity analysis.
6. Simulation backend integration.
7. Quantum state and output-distribution comparison.
8. Statistical analysis.
9. Resource and performance profiling.
10. Reproducible scientific experiment execution.
11. Automated visualization.
12. Machine-readable research reports.

The framework will prioritize scientific correctness, transparent mathematical assumptions, independent reproducibility and extensibility.

It must work independently of any proprietary quantum hardware or vendor-specific platform.

## 2. Problem Statement

Researchers working with photonic quantum computing frequently need to evaluate circuit behavior under realistic optical imperfections.

However, experimental workflows can be fragmented across different simulators, custom Python scripts, independent noise implementations and manually generated analysis reports.

This creates several problems:

- Inconsistent benchmark configurations.
- Difficulties reproducing published results.
- Inconsistent physical noise assumptions.
- Different representations of quantum states.
- Difficulty comparing compatible simulation backends.
- Lack of standardized experiment metadata.
- Repeated implementation of analysis and visualization utilities.
- Difficulty tracing a benchmark result to its exact configuration and software environment.

PhoBench-CV aims to address these problems by providing a standardized experimental workflow.

### Core research problem

How can photonic quantum circuit performance be evaluated consistently and reproducibly under configurable optical imperfections, while preserving the physical assumptions and limitations of each simulation backend?

## 3. Product Vision

Build an open-source scientific infrastructure layer for photonic quantum computing research.

PhoBench-CV should become a reusable tool for researchers who need to:

- Design controlled numerical experiments.
- Evaluate photonic circuit robustness.
- Analyze physical imperfections.
- Compare simulation results.
- Produce reproducible research datasets.
- Generate publication-quality visualizations.
- Share benchmark configurations with other laboratories.

### Long-term vision

Establish PhoBench-CV as a community-driven benchmarking ecosystem for continuous-variable photonic quantum computing.

## 4. Target Users

### 4.1 Quantum Researchers

Requirements:

- Define experiments without implementing entire simulation workflows.
- Configure optical noise.
- Analyze state and measurement outputs.
- Generate reproducible results.

### 4.2 Academic Research Laboratories

Requirements:

- Standardized benchmark suites.
- Experiment configuration sharing.
- Automated reports.
- Validation against analytical results.
- Reproducible datasets.

### 4.3 Quantum Software Developers

Requirements:

- Stable Python APIs.
- Backend integration interfaces.
- Extensible noise models.
- Custom metric implementations.
- Automated testing.

### 4.4 Quantum Hardware Organizations

Requirements:

- Hardware-independent benchmark definitions.
- Optional external hardware adapters.
- Consistent experiment records.
- Simulation-to-experiment comparison.

Hardware support is a future extension, not an MVP dependency.

## 5. Product Goals

### Primary goals

**G-01:** Provide a unified Python API for photonic quantum benchmarking.

**G-02:** Implement physically meaningful and documented noise models.

**G-03:** Support controlled parameter sweeps.

**G-04:** Provide mathematically defined performance metrics.

**G-05:** Integrate at least one supported photonic simulation backend.

**G-06:** Provide reproducible experiment execution.

**G-07:** Generate publication-ready figures and machine-readable reports.

**G-08:** Validate core scientific calculations against analytical or independently established reference results.

### Secondary goals

- Multiple simulation backend support.
- Custom benchmark registration.
- Extensible metric system.
- Benchmark dataset management.
- Command-line interface.
- Optional experiment parallelization.

## 6. Non-Goals

The initial release must NOT attempt to:

1. Build a complete photonic quantum simulator from scratch.
2. Replace Strawberry Fields, Perceval or Piquasso.
3. Implement physical quantum hardware control.
4. Claim experimental validation without actual experimental measurements.
5. Claim quantum advantage.
6. Claim hardware fidelity based solely on simulator outputs.
7. Provide proprietary OJANVU hardware specifications.
8. Depend on cloud services.
9. Require GPU hardware.
10. Implement every possible CV quantum operation.

These exclusions protect the project's scientific focus.

## 7. Product Scope

### 7.1 MVP Scope

The first release must include:

| Module | Required functionality |
|---|---|
| Experiment Core | Experiment definitions and execution |
| Circuit Registry | Reusable benchmark circuits |
| State Models | CV state representations and metadata |
| Noise Engine | Optical loss and detector inefficiency |
| Squeezing Models | Squeezing parameters and state preparation |
| Backend Interface | Standard simulation interface |
| First Backend | Strawberry Fields adapter |
| Metrics | Fidelity and output-distribution comparison |
| Parameter Sweep | Multi-dimensional experiments |
| Statistics | Repeated trials and uncertainty |
| Visualization | Heatmaps, curves and comparison plots |
| Reporting | JSON, CSV and Markdown |
| Reproducibility | Seeds, configuration and version tracking |
| CLI | Experiment execution from terminal |

### 7.2 Version 0.2

- Perceval integration for compatible optical circuit experiments.
- Piquasso integration for compatible simulation models.
- More benchmark families.
- Improved resource profiling.
- Statistical analysis extensions.
- Dataset export improvements.

### 7.3 Version 0.3

- Custom user-defined noise models.
- Advanced Gaussian-state analysis.
- Additional measurement models.
- Experiment comparison tools.
- Automated benchmark suites.

### 7.4 Version 1.0

- Stable public API.
- Complete scientific documentation.
- Comprehensive test coverage.
- Reproducible reference datasets.
- Independent reproduction examples.
- Published research methodology.
- DOI-backed software release.

## 8. Core User Workflows

### Workflow A: Run a basic benchmark

1. Install PhoBench-CV.
2. Import the Python package.
3. Select a benchmark circuit.
4. Select a compatible backend.
5. Configure circuit parameters.
6. Execute the experiment.
7. Calculate performance metrics.
8. Export the result.

### Workflow B: Evaluate optical loss

1. Select a photonic circuit.
2. Configure ideal baseline conditions.
3. Execute baseline simulation.
4. Configure optical transmissivity.
5. Execute noisy simulation.
6. Compare results.
7. Generate loss sensitivity plots.
8. Export results and metadata.

### Workflow C: Evaluate detector efficiency

1. Select a measurement-compatible benchmark.
2. Define detector efficiency.
3. Configure sampling parameters.
4. Run repeated simulations.
5. Calculate output-distribution differences.
6. Estimate statistical uncertainty.
7. Generate analysis reports.

### Workflow D: Run parameter sweeps

1. Define independent variables.
2. Define parameter ranges.
3. Configure experiment combinations.
4. Execute each configuration.
5. Collect results.
6. Analyze parameter interactions.
7. Generate heatmaps and reports.

### Workflow E: Reproduce a published experiment

1. Import an experiment manifest.
2. Verify required backend availability.
3. Check framework and backend versions.
4. Restore configuration and random seeds.
5. Execute the experiment.
6. Compare results against the supplied reference.
7. Generate a reproducibility report.

## 9. Scientific Benchmark Families

The following benchmark families define the initial research scope.

### BF-01: Gaussian State Preparation

Evaluate:

- Vacuum state preparation.
- Coherent states.
- Single-mode squeezed states.
- Two-mode squeezed states.
- Gaussian state transformations.

### BF-02: Optical Interference

Evaluate:

- Beam splitter transformations.
- Phase shifters.
- Two-mode interference.
- Interferometric output distributions.

### BF-03: Optical Loss Sensitivity

Evaluate:

- Single-mode loss.
- Multi-mode loss.
- Different transmissivity values.
- Circuit-dependent loss sensitivity.

### BF-04: Detector Inefficiency

Evaluate:

- Ideal detection.
- Inefficient detection.
- Threshold detection where supported.
- Photon-number-resolving detection where supported.

### BF-05: Squeezing Sensitivity

Evaluate:

- Different squeezing strengths.
- Squeezing-dependent output behavior.
- Sensitivity to state preparation parameters.

### BF-06: Combined Noise

Evaluate:

- Optical loss + detector inefficiency.
- Optical loss + finite squeezing.
- Detector inefficiency + finite squeezing.
- Combined imperfections.

### BF-07: Backend Consistency

Evaluate compatible circuits across supported simulation backends.

Only compare configurations that represent equivalent physical models, state conventions, measurement semantics and numerical approximations.

## 10. Product Success Metrics

The following are engineering acceptance targets, not pre-existing performance claims.

| Metric | Initial target |
|---|---|
| Core test coverage | At least 90% |
| Core analytical validation | All implemented reference cases pass |
| Backend support | At least one stable backend |
| Reproducibility | Identical deterministic results for deterministic workloads |
| Experiment manifests | 100% of completed experiments |
| Report generation | JSON, CSV and Markdown |
| Documentation | All public APIs documented |
| Installation | Successful clean installation |
| CI | All required checks pass |
| Critical defects | Zero unresolved release-blocking defects |

## 11. Research Deliverables

The project must produce more than source code.

Required research outputs:

1. Open-source Python library.
2. Scientific methodology document.
3. Benchmark definitions.
4. Mathematical noise-model documentation.
5. Validation datasets.
6. Experimental result datasets.
7. Reproducibility manifests.
8. Benchmark visualization collection.
9. Technical research manuscript.
10. Software citation metadata.

---

# PART II — TECHNICAL REQUIREMENTS SPECIFICATION (TRS)

## 12. Technology Stack

### 12.1 Core language

Python 3.11 or later.

The package should initially support Python 3.11, 3.12 and 3.13, subject to dependency compatibility.

### 12.2 Required technologies

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| NumPy | Numerical computing |
| SciPy | Scientific computation |
| SymPy | Symbolic mathematical validation where useful |
| Pydantic | Experiment configuration validation |
| Matplotlib | Visualization |
| Pandas | Tabular experiment results |
| NetworkX | Optional circuit graph analysis |
| pytest | Testing |
| Hypothesis | Property-based testing |
| Ruff | Linting and formatting |
| mypy | Static type checking |
| Sphinx | Documentation |
| GitHub Actions | CI/CD |
| Typer | CLI |
| Rich | Terminal output |

### 12.3 Optional dependencies

- Strawberry Fields: Initial simulation backend.
- Perceval: Future compatible backend.
- Piquasso: Future compatible backend.
- Jupyter: Interactive examples.
- psutil: Resource profiling.
- h5py: Large numerical datasets.
- pyarrow: Optional efficient tabular storage.

All optional dependencies must remain optional.

The package must not require every simulator to be installed.

## 13. System Architecture

The framework must use a layered architecture.

```text
                    USER APPLICATION
                           |
               Python API / CLI / Notebooks
                           |
                    EXPERIMENT CORE
                           |
             Experiment Configuration Layer
                           |
       +-------------------+-------------------+
       |                   |                   |
  Circuit Registry    Noise Engine        Metrics Engine
       |                   |                   |
       +-------------------+-------------------+
                           |
                    BACKEND INTERFACE
                           |
                +----------+----------+
                |          |          |
             Backend 1  Backend 2  Backend 3
                |          |          |
             Strawberry  Perceval   Piquasso
                Fields   (Future)   (Future)
                |
              RESULTS
                |
        Analysis and Statistics
                |
        Visualization and Reports
                |
       JSON / CSV / HDF5 / PNG / PDF
```

### Architectural rules

- The core framework must never directly depend on a particular simulator.
- Backend-specific code must remain isolated.
- Physical noise definitions must be separated from backend-specific implementations.
- Every backend must declare its supported operations and limitations.
- Metrics must not silently compare incompatible data representations.
- All experiment results must preserve their configuration provenance.

## 14. Package Structure

The following is the target source structure.

```text
phobench-cv/
│
├── src/
│   └── phobench/
│       │
│       ├── __init__.py
│       ├── version.py
│       │
│       ├── core/
│       │   ├── experiment.py
│       │   ├── configuration.py
│       │   ├── execution.py
│       │   ├── registry.py
│       │   ├── results.py
│       │   └── exceptions.py
│       │
│       ├── states/
│       │   ├── base.py
│       │   ├── gaussian.py
│       │   ├── covariance.py
│       │   ├── density_matrix.py
│       │   └── validation.py
│       │
│       ├── circuits/
│       │   ├── base.py
│       │   ├── gaussian.py
│       │   ├── interference.py
│       │   ├── squeezing.py
│       │   └── registry.py
│       │
│       ├── noise/
│       │   ├── base.py
│       │   ├── optical_loss.py
│       │   ├── detector.py
│       │   ├── squeezing.py
│       │   └── composition.py
│       │
│       ├── backends/
│       │   ├── base.py
│       │   ├── capabilities.py
│       │   └── strawberryfields/
│       │       ├── adapter.py
│       │       ├── conversion.py
│       │       └── operations.py
│       │
│       ├── metrics/
│       │   ├── base.py
│       │   ├── fidelity.py
│       │   ├── trace_distance.py
│       │   ├── distributions.py
│       │   ├── success_probability.py
│       │   └── resources.py
│       │
│       ├── sweeps/
│       │   ├── parameters.py
│       │   ├── runner.py
│       │   └── aggregation.py
│       │
│       ├── statistics/
│       │   ├── uncertainty.py
│       │   ├── confidence.py
│       │   ├── bootstrap.py
│       │   └── hypothesis.py
│       │
│       ├── analysis/
│       │   ├── comparison.py
│       │   ├── sensitivity.py
│       │   └── interactions.py
│       │
│       ├── profiling/
│       │   ├── execution_time.py
│       │   └── memory.py
│       │
│       ├── visualization/
│       │   ├── plots.py
│       │   ├── heatmaps.py
│       │   └── distributions.py
│       │
│       ├── reporting/
│       │   ├── json.py
│       │   ├── csv.py
│       │   ├── markdown.py
│       │   └── manifest.py
│       │
│       └── cli/
│           └── main.py
│
├── benchmarks/
│   ├── gaussian/
│   ├── interference/
│   ├── loss/
│   ├── detector/
│   └── combined_noise/
│
├── examples/
├── datasets/
├── docs/
├── papers/
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── physics/
│   ├── regression/
│   └── reproducibility/
│
├── .github/
│   └── workflows/
│
├── pyproject.toml
├── README.md
├── LICENSE
├── CITATION.cff
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── CHANGELOG.md
└── .gitignore
```

## 15. Functional Requirements

### FR-001: Experiment Definition

The framework shall provide a programmatic experiment definition API.

Required attributes:

- Experiment ID.
- Experiment name.
- Description.
- Circuit definition.
- Backend.
- Circuit parameters.
- Noise configuration.
- Measurement configuration.
- Execution settings.
- Random seed.
- Metadata.

Acceptance criteria:

- Invalid configurations must fail before execution.
- Valid experiments must be serializable.
- Every execution must generate a unique execution ID.
- Experiment definitions must be separate from execution results.

### FR-002: Circuit Registry

The framework shall maintain a registry of reusable benchmark circuits.

Required features:

- Register circuits.
- Retrieve circuits by name.
- Validate circuit parameters.
- List available benchmark circuits.
- Document supported operations.
- Record circuit version.

Acceptance criteria:

- Duplicate identifiers must be handled explicitly.
- Every circuit must have documented physical assumptions.
- Circuits must declare mode count and supported operations.
- Circuit definitions must be reproducible.

### FR-003: Quantum State Representation

The framework shall support normalized representations of continuous-variable quantum states.

Initial support:

- Pure-state vectors in a truncated Fock basis.
- Density matrices.
- Gaussian-state first moments.
- Gaussian-state covariance matrices.

State metadata:

- Number of modes.
- Hilbert-space truncation dimension where applicable.
- Quadrature convention.
- Units and normalization convention.
- State representation type.

The implementation must explicitly distinguish finite-dimensional truncations from exact infinite-dimensional CV states.

### FR-004: Optical Loss Model

Implement a bosonic pure-loss channel.

For transmissivity η:

```text
0 <= η <= 1
```

The channel is represented by coupling the optical mode to an environmental vacuum mode through a beam splitter and tracing out the environment.

For quadrature vectors:

```text
d_out = sqrt(η) * d_in
```

For covariance matrices:

```text
V_out = η * V_in + (1 - η) * V_vac
```

The exact value of V_vac depends on the selected quadrature convention.

Acceptance criteria:

- η = 1 must reproduce the identity channel.
- η = 0 must produce the environmental vacuum state.
- Intermediate values must agree with an independent reference calculation.
- The output state must satisfy physicality conditions within numerical tolerance.

### FR-005: Detector Inefficiency

Implement detector inefficiency through a clearly defined measurement model.

For an inefficient photon-number-resolving detector, use a binomial loss model:

```text
P(m | n, η) = C(n,m) η^m (1-η)^(n-m)
```

Where:

- n is the incident photon number.
- m is the detected photon number.
- η is detector efficiency.

For input photon-number distribution P(n):

```text
P_detected(m) = Σ[n=m to infinity] P(n) P(m | n, η)
```

In numerical implementations, the sum must account for the selected truncation and report any truncation limitations.

Do not assume that this model describes every detector type.

Threshold detectors require a separately defined model.

Acceptance criteria:

- η = 1 must reproduce ideal photon-number detection.
- η = 0 must result in zero detected photons in the idealized loss-only model.
- Probability distributions must normalize within numerical tolerance.
- Model assumptions must be documented.

### FR-006: Squeezing

Support single-mode squeezing as a circuit operation and state preparation parameter.

Use the documented squeezing convention:

```text
S(r) = exp[ r/2 * (a² - a†²) ]
```

The exact sign convention and phase must be verified against the backend adapter.

The framework shall:

- Accept real squeezing parameters.
- Support an optional squeezing phase.
- Record squeezing in dB where applicable.
- Validate parameters.
- Track conventions.

For vacuum input and an ideal single-mode squeezer, validate the expected quadrature variance behavior.

### FR-007: Noise Composition

Allow multiple compatible noise channels to be applied in a documented sequence.

Required capabilities:

- Apply individual noise models.
- Compose multiple noise models.
- Preserve model parameters.
- Record channel ordering.
- Reject unsupported compositions.

The framework must distinguish physically equivalent channel compositions from merely sequentially applied approximations.

### FR-008: Backend Interface

Create an abstract backend interface.

Required methods:

```python
class Backend:
    def capabilities(self):
        ...

    def compile(self, circuit, configuration):
        ...

    def run(self, compiled_circuit, configuration):
        ...

    def get_state(self):
        ...

    def get_measurements(self):
        ...

    def metadata(self):
        ...
```

The final interface may use typed abstract classes and result objects rather than these illustrative signatures.

Every backend must expose:

- Name and version.
- Supported operations.
- State representations.
- Measurement methods.
- Supported noise models.
- Numerical precision.
- Limitations.

Unsupported operations must raise explicit errors.

### FR-009: Strawberry Fields Integration

The first official adapter shall integrate Strawberry Fields.

Requirements:

- Lazy optional import.
- Version compatibility checks.
- Circuit conversion.
- Operation conversion.
- Measurement extraction.
- State extraction where supported.
- Noise-model compatibility validation.
- Backend metadata.

The adapter must never silently substitute a different physical operation when a requested operation is unsupported.

### FR-010: Metric Engine

Implement the following metrics.

**A. State Fidelity**

For pure states:

```text
F = |<ψ|φ>|²
```

For mixed states, implement a documented quantum fidelity convention.

If using squared Uhlmann fidelity:

```text
F(ρ,σ) = [Tr(sqrt(sqrt(ρ) σ sqrt(ρ)))]²
```

The documentation must distinguish squared fidelity from root fidelity.

**B. Trace Distance**

```text
D(ρ,σ) = 1/2 * Tr(|ρ - σ|)
```

**C. Total Variation Distance**

For discrete output distributions:

```text
TV(P,Q) = 1/2 * Σx |P(x)-Q(x)|
```

**D. Success Probability**

Calculate success probability according to the explicitly defined benchmark event.

**E. Resource Metrics**

Record:

- Execution time.
- Peak memory where available.
- Circuit mode count.
- Circuit operation count.
- State-space dimension.
- Backend-reported numerical resource usage where available.

Do not confuse simulation resource consumption with physical hardware resource consumption.

Acceptance criteria:

- Metrics must have mathematical definitions.
- Inputs must be validated.
- Metric outputs must identify units and conventions.
- Undefined or unsupported metrics must not return fabricated values.

### FR-011: Parameter Sweep Engine

Support:

- Single-variable sweeps.
- Multi-variable grid sweeps.
- Repeated trials.
- Parameter constraints.
- Execution cancellation.
- Progress reporting.
- Failed experiment recording.

Each result must contain the exact parameter combination.

### FR-012: Statistical Engine

Support:

- Mean.
- Standard deviation.
- Standard error.
- Confidence intervals.
- Bootstrap confidence intervals.
- Repeated trial aggregation.
- Distribution comparison.
- Optional hypothesis testing.

Statistical requirements:

- Identify the independent experimental unit.
- Avoid treating correlated samples as independent observations.
- Record sample counts.
- State the confidence interval method.
- Report assumptions and limitations.
- Correct for multiple comparisons when applicable.

### FR-013: Visualization

Generate:

- Parameter sensitivity curves.
- Optical loss response curves.
- Detector efficiency curves.
- Squeezing response curves.
- Two-dimensional heatmaps.
- Output-distribution comparisons.
- Backend comparison plots.
- Resource scaling plots.

Requirements:

- Publication-quality export.
- Configurable DPI.
- Axis labels with units.
- Reproducible plotting configuration.
- Error bars where applicable.
- No misleading axis truncation or unlabeled normalization.

### FR-014: Reporting

Every completed experiment shall produce a structured report.

Formats:

- JSON.
- CSV for tabular results.
- Markdown.
- PNG and PDF figures.

Report contents:

1. Experiment identification.
2. Software versions.
3. Backend information.
4. Physical assumptions.
5. Circuit details.
6. Noise parameters.
7. Execution configuration.
8. Metrics.
9. Statistical results.
10. Warnings.
11. Reproducibility information.

### FR-015: Reproducibility

The framework shall record:

- Random seed.
- Python version.
- PhoBench-CV version.
- Backend version.
- Dependency versions.
- Platform information.
- Circuit configuration.
- Noise configuration.
- Execution configuration.
- Experiment manifest checksum.

Randomness must be managed through explicit random generators rather than uncontrolled global random state.

Deterministic experiments must be reproducible under equivalent software and numerical environments.

Stochastic simulations may show statistical equivalence rather than bit-for-bit identical outputs, depending on backend capabilities.

### FR-016: CLI

Provide the following commands:

```bash
phobench list
phobench info
phobench validate experiment.yaml
phobench run experiment.yaml
phobench reproduce manifest.json
phobench report results/
phobench backends
```

The CLI must provide:

- Clear errors.
- Exit codes.
- Progress reporting.
- Configuration validation.
- Output directory selection.
- Logging controls.

### FR-017: Extensibility

Developers must be able to register:

- Custom circuits.
- Custom backends.
- Custom noise models.
- Custom metrics.
- Custom report exporters.

The extension interface must be documented and versioned.

---

# PART III — MATHEMATICAL AND SCIENTIFIC REQUIREMENTS

## 16. Mathematical Foundations

Scientific correctness is the highest-priority requirement.

All mathematical implementations must explicitly declare conventions.

### 16.1 Quadrature conventions

Use a documented convention for:

```text
x = (a + a†) / sqrt(2)
p = (a - a†) / (i * sqrt(2))
```

This convention gives:

```text
[x,p] = i
```

The vacuum covariance matrix for one mode is:

```text
V_vac = 1/2 * I
```

If a backend uses another normalization, conversion must be explicit.

### 16.2 Gaussian states

Represent an n-mode Gaussian state using:

- First-moment vector d.
- Covariance matrix V.

The covariance matrix must satisfy the uncertainty relation:

```text
V + iΩ/2 >= 0
```

Where Ω is the symplectic form corresponding to the selected quadrature ordering.

For the ordering:

```text
(x1, p1, x2, p2, ...)
```

Use:

```text
Ω = direct_sum([[0,1],[-1,0]], n)
```

Numerical physicality checks must account for floating-point tolerance.

### 16.3 Gaussian transformations

For a Gaussian transformation:

```text
d_out = S d_in + d_shift
```

```text
V_out = S V_in Sᵀ + N
```

Where:

- S is the symplectic transformation.
- d_shift is a displacement vector.
- N is added noise.

Validate symplectic transformations using:

```text
S Ω Sᵀ = Ω
```

### 16.4 Pure-loss channel

For a vacuum-environment pure-loss channel:

```text
d_out = sqrt(η) d_in
```

```text
V_out = ηV_in + (1-η)V_vac
```

This is the required baseline model.

Thermal-loss channels may be implemented later as an extension.

### 16.5 Statistical measurement distributions

For sampled output data:

- Record shot count.
- Record sample space.
- Record normalization.
- Record measurement model.
- Record truncation.
- Record postselection conditions.

Use suitable statistical estimators for the actual sampling process.

---

# PART IV — NON-FUNCTIONAL REQUIREMENTS

## 17. Performance Requirements

The framework should operate on ordinary developer workstations.

Initial development must not require:

- GPU.
- Quantum hardware.
- Cloud infrastructure.
- Paid software.
- External APIs.

Performance requirements:

- Avoid unnecessary state copies.
- Use vectorized numerical operations.
- Support configurable Fock truncation.
- Detect memory-intensive configurations.
- Provide execution profiling.
- Support optional parallel execution for independent sweeps.

Do not promise universal execution-time targets because CV simulation complexity depends heavily on state representation, mode count, truncation and backend.

### Memory safety

Before allocating large state arrays:

1. Estimate required memory.
2. Compare against configurable limits.
3. Warn or reject dangerous allocations.
4. Explain the reason.
5. Allow controlled overrides.

## 18. Reliability

Requirements:

- No silent numerical failures.
- No silent backend substitution.
- No corrupted experiment manifests.
- No incomplete result marked as successful.
- Explicit numerical warnings.
- Structured exception handling.
- Recoverable failed sweep records.

## 19. Security

Requirements:

- No automatic execution of imported experiment files.
- No arbitrary Python evaluation from YAML.
- Safe YAML parsing.
- Validate all external experiment configurations.
- No hardcoded credentials.
- No telemetry by default.
- No network requirement for local execution.

## 20. API Stability

- Public APIs must be documented.
- Experimental APIs must be marked.
- Deprecations must have migration guidance.
- Semantic versioning must be used.
- Breaking changes must be documented.

---

# PART V — DATA MODELS AND FILE FORMATS

## 21. Experiment Configuration Schema

Support YAML and JSON configuration.

Illustrative YAML:

```yaml
schema_version: "1.0"

experiment:
  id: "loss-sensitivity-001"
  name: "Optical Loss Sensitivity"
  description: "Evaluate a photonic circuit under pure loss."

circuit:
  name: "two_mode_interference"
  version: "1.0"
  parameters:
    modes: 2
    phase: 1.57079632679

backend:
  name: "strawberryfields"
  configuration:
    engine: "fock"
    cutoff: 10

noise:
  channels:
    - type: "optical_loss"
      transmissivity: 0.95

measurement:
  type: "fock"
  shots: 10000

execution:
  seed: 42
  repetitions: 10

analysis:
  metrics:
    - "state_fidelity"
    - "trace_distance"
    - "total_variation_distance"

output:
  directory: "./results/loss-sensitivity-001"
  formats:
    - "json"
    - "csv"
    - "markdown"
    - "png"
```

This is an illustrative configuration. The actual schema must reject unsupported combinations, and the circuit's measurement and state representations must be compatible with the selected backend.

## 22. Experiment Result Schema

Every result should contain:

```json
{
  "schema_version": "1.0",
  "experiment_id": "loss-sensitivity-001",
  "execution_id": "generated-unique-id",
  "status": "completed",
  "framework": {
    "name": "phobench-cv",
    "version": "0.1.0"
  },
  "backend": {
    "name": "strawberryfields",
    "version": "backend-version"
  },
  "configuration": {},
  "metrics": {},
  "statistics": {},
  "resource_usage": {},
  "warnings": [],
  "reproducibility": {}
}
```

All result fields must be validated against a versioned schema.

NaN and infinity must not be silently emitted into non-standard JSON.

---

# PART VI — TESTING AND VALIDATION

## 23. Testing Strategy

PhoBench-CV must use a layered test strategy.

### 23.1 Unit Tests

Test every core component independently.

Examples:

- Configuration validation.
- State normalization.
- Covariance matrix validation.
- Noise channel parameter validation.
- Metric calculations.
- Serialization.
- Registry operations.

### 23.2 Physics Validation Tests

These tests are mandatory.

**Test 1: Vacuum state**

- Verify expected first moments.
- Verify expected covariance.
- Verify physicality.

**Test 2: Identity optical channel**

- Apply transmissivity η = 1.
- Confirm state preservation.

**Test 3: Complete optical loss**

- Apply η = 0.
- Confirm vacuum-environment output.

**Test 4: Gaussian squeezing**

- Validate covariance transformations.
- Compare with analytical single-mode squeezing results.

**Test 5: Detector efficiency**

- Verify the binomial detection model.
- Confirm probability normalization.
- Check η = 0 and η = 1 boundaries.

**Test 6: Fidelity**

- Same state must produce fidelity 1.
- Orthogonal pure states must produce fidelity 0.
- Results must lie within [0,1] within numerical tolerance.

**Test 7: Trace distance**

- Identical states must produce zero.
- Results must lie within [0,1].

**Test 8: Distribution distance**

- Identical normalized distributions must produce zero total variation distance.
- Maximum valid total variation distance must not exceed 1.

**Test 9: Reproducibility**

- Identical deterministic configurations must reproduce their results.
- Stochastic tests must reproduce results under deterministic backend seed control where supported.

### 23.3 Integration Tests

Validate:

- Experiment to backend conversion.
- Backend execution.
- Result extraction.
- Metric calculation.
- Reporting.
- Reproduction from saved manifests.

### 23.4 Regression Tests

Maintain fixed analytical reference cases and numerical regression fixtures.

Do not blindly require exact floating-point equality across different BLAS implementations or backend versions.

### 23.5 Property-Based Tests

Use Hypothesis to test:

- Valid physical parameter ranges.
- State dimensions.
- Probability normalization.
- Symmetry of covariance matrices.
- Metric bounds.
- Serialization round trips.

### 23.6 External Validation

Before publication:

- Reproduce selected analytical examples.
- Compare selected results with independent calculations.
- Compare supported backends for equivalent models.
- Document deviations.
- Invite independent users to reproduce the published experiment.

---

# PART VII — RESEARCH EXPERIMENT DESIGN

## 24. Initial Scientific Study

### Proposed paper title

**PhoBench-CV: An Open-Source Framework for Reproducible Noise Sensitivity Benchmarking of Continuous-Variable Photonic Quantum Circuits**

### Primary research question

How do optical loss, detector inefficiency and finite squeezing influence the output accuracy and computational behavior of continuous-variable photonic quantum circuits?

### Research hypotheses

**H1:** Optical loss changes the measured output behavior of selected photonic benchmark circuits in a predictable manner.

**H2:** Detector inefficiency introduces measurable changes in sampled measurement distributions.

**H3:** The interaction between optical loss and detector inefficiency can differ from the effects predicted by examining either imperfection independently.

**H4:** Different circuit structures exhibit different sensitivities to the same physical imperfections.

These are hypotheses to test, not findings to assume.

## 25. Experimental Design

### Independent variables

| Variable | Proposed values |
|---|---|
| Optical transmissivity | 0.70, 0.80, 0.90, 0.95, 0.99, 1.00 |
| Detector efficiency | 0.70, 0.80, 0.90, 0.95, 0.99, 1.00 |
| Squeezing | 0, 3, 6, 9, 12, 15 dB |
| Repetitions | Initially 10, then power-analysis based |
| Shots | Initially 10,000 per measurement experiment |

These values are an initial experimental design and must be adjusted to the capabilities and numerical convergence of each circuit and backend.

### Controlled variables

- Circuit structure.
- Initial state.
- Measurement definition.
- Backend.
- Numerical cutoff.
- Sampling procedure.
- Random seed policy.
- Analysis methodology.

### Experiment groups

**Group A: Ideal baseline**

All noise parameters set to ideal values.

**Group B: Optical loss**

Change transmissivity while holding other parameters constant.

**Group C: Detector inefficiency**

Change detector efficiency while holding other parameters constant.

**Group D: Squeezing sensitivity**

Change squeezing parameters under a fixed circuit and measurement model.

**Group E: Combined imperfections**

Study interaction effects between optical loss, detector inefficiency and finite squeezing.

### Dependent variables

- State fidelity.
- Trace distance.
- Total variation distance.
- Success probability.
- Output-distribution properties.
- Execution time.
- Peak memory.
- Numerical convergence indicators.

### Analysis

- Descriptive statistics.
- Confidence intervals.
- Parameter sensitivity curves.
- Interaction analysis.
- Regression where appropriate.
- Multiple-comparison correction where applicable.

The manuscript must report null and negative results.

## 26. Numerical Convergence Requirements

Fock-space simulations require careful truncation management.

The framework must:

1. Record the cutoff dimension.
2. Monitor truncation sensitivity.
3. Repeat selected experiments with increasing cutoffs.
4. Compare observables between successive cutoffs.
5. Identify when numerical convergence is insufficient.
6. Report convergence tolerances.

A benchmark must not be presented as physically reliable merely because a simulator returns a numerical result.

---

# PART VIII — DOCUMENTATION AND OPEN-SOURCE REQUIREMENTS

## 27. Documentation

Required documentation sections:

1. Introduction.
2. Installation.
3. Quick start.
4. Architecture.
5. Scientific conventions.
6. Mathematical foundations.
7. State representations.
8. Noise models.
9. Backend integrations.
10. Benchmark definitions.
11. Metrics.
12. Statistical analysis.
13. Reproducibility.
14. API reference.
15. CLI reference.
16. Contribution guide.
17. Known limitations.
18. Research methodology.

Every implemented physical model must include:

- Mathematical definition.
- Physical assumptions.
- Supported input states.
- Numerical limitations.
- Reference implementation or analytical test.
- Example usage.

## 28. Open-Source Requirements

Repository:

`github.com/<approved-organization>/phobench-cv`

Package:

`pip install phobench-cv`

Import:

`import phobench`

Required repository assets:

- README.md
- LICENSE
- CITATION.cff
- CONTRIBUTING.md
- CODE_OF_CONDUCT.md
- SECURITY.md
- CHANGELOG.md
- pyproject.toml
- Documentation.
- Tests.
- Example experiments.
- Research methodology.

### Licensing

Use Apache-2.0, subject to a dependency and licensing audit.

All dependency licenses must be reviewed for compatibility.

### Release process

- Version 0.1.0: Initial functional research prototype.
- Version 0.2.0: Expanded benchmark and integration support.
- Version 0.3.0: Advanced analysis and validation.
- Version 1.0.0: Stable public research release.

### Research citation

Provide a `CITATION.cff` file and archive each stable release on Zenodo for a version-specific DOI.

---

# PART IX — DEVELOPMENT AND DELIVERY PLAN

## 29. Development Milestones

### Milestone 1: Research Foundations

Deliverables:

- Literature review.
- Mathematical conventions.
- Scientific requirements.
- Benchmark specification.
- Backend capability assessment.

Exit criteria:

All implemented physics models have documented definitions and reference cases.

### Milestone 2: Core Framework

Deliverables:

- Python package structure.
- Experiment configuration.
- Circuit registry.
- State abstractions.
- Typed results.
- Serialization.

Exit criteria:

A valid experiment can be configured, validated and serialized.

### Milestone 3: Physics Engine

Deliverables:

- Optical loss.
- Detector inefficiency.
- Squeezing models.
- Noise composition.
- Analytical validation.

Exit criteria:

All reference physics tests pass.

### Milestone 4: Backend Integration

Deliverables:

- Backend interface.
- Strawberry Fields adapter.
- Capability detection.
- Circuit translation.
- Measurement extraction.

Exit criteria:

At least one complete benchmark executes successfully through the adapter.

### Milestone 5: Metrics and Analysis

Deliverables:

- Fidelity.
- Trace distance.
- Distribution metrics.
- Parameter sweeps.
- Statistical analysis.
- Resource profiling.

Exit criteria:

All metric reference cases pass.

### Milestone 6: Reporting and CLI

Deliverables:

- JSON reports.
- CSV exports.
- Markdown reports.
- Plots.
- Command-line interface.
- Reproduction commands.

Exit criteria:

A benchmark can be executed from YAML and reproduced from its saved manifest.

### Milestone 7: Research Validation

Deliverables:

- Initial experiment suite.
- Convergence analysis.
- Sensitivity analysis.
- Reference datasets.
- Independent comparison.

Exit criteria:

The research results can be independently reproduced under documented conditions.

### Milestone 8: Open-Source Release

Deliverables:

- Public GitHub repository.
- PyPI package.
- Complete documentation.
- Release notes.
- Zenodo archive.
- Initial research manuscript.

Exit criteria:

A clean environment can install the package and run all published examples.

## 30. Definition of Done

The project is not complete simply because all modules exist.

A module is complete only when:

- Its requirements are implemented.
- Its public API is documented.
- Its mathematical assumptions are documented.
- Unit tests pass.
- Applicable physics validation tests pass.
- Error conditions are handled.
- Numerical limitations are documented.
- An example demonstrates correct usage.
- Its outputs are reproducible.

The first public release must satisfy all critical requirements and must not contain unresolved scientific correctness defects.

---

# PART X — RISKS AND MITIGATION

## 31. Major Project Risks

| Risk | Mitigation |
|---|---|
| Duplicate functionality | Thorough literature and software review |
| Incorrect noise physics | Analytical validation and independent reference calculations |
| Backend incompatibility | Capability declarations and explicit conversion |
| Incorrect metric interpretation | Mathematical definitions and unit tests |
| Fock truncation errors | Convergence analysis |
| Excessive memory use | Allocation estimates and configurable limits |
| Weak research novelty | Establish research gap before claiming novelty |
| Unreproducible results | Versioned manifests and explicit random seeds |
| Scope expansion | Strict MVP and milestone gates |
| Unsupported hardware claims | Keep initial framework hardware-independent |

## 32. Final Acceptance Checklist

### Product

- [ ] Clear project scope.
- [ ] Defined users and workflows.
- [ ] Documented benchmark families.
- [ ] Stable Python API.

### Scientific implementation

- [ ] Gaussian state representation.
- [ ] Covariance matrix validation.
- [ ] Optical loss implementation.
- [ ] Detector inefficiency implementation.
- [ ] Squeezing implementation.
- [ ] Noise composition.
- [ ] Fidelity calculation.
- [ ] Trace distance.
- [ ] Output-distribution metrics.
- [ ] Numerical convergence checks.

### Engineering

- [ ] Backend abstraction.
- [ ] Strawberry Fields adapter.
- [ ] Experiment configuration.
- [ ] Parameter sweep engine.
- [ ] Statistical engine.
- [ ] CLI.
- [ ] Reporting.
- [ ] Reproducibility manifests.

### Quality

- [ ] Unit tests.
- [ ] Physics tests.
- [ ] Integration tests.
- [ ] Regression tests.
- [ ] Property-based tests.
- [ ] CI/CD.
- [ ] Static typing.
- [ ] Documentation.

### Publication

- [ ] Literature review.
- [ ] Research gap.
- [ ] Experimental design.
- [ ] Analytical validation.
- [ ] Convergence analysis.
- [ ] Experimental datasets.
- [ ] Research manuscript.
- [ ] Software DOI.

---

# PART XI — RESEARCH AND PUBLICATION STRATEGY

## 33. Proposed Research Manuscript

**Working title:**

PhoBench-CV: An Open-Source Framework for Reproducible Noise Sensitivity Benchmarking of Continuous-Variable Photonic Quantum Circuits

### Proposed manuscript contributions

1. A modular open-source framework for reproducible CV photonic benchmarking.
2. A unified representation of supported circuit experiments and physical noise configurations.
3. A validated implementation of selected photonic noise models.
4. A reproducible experimental study of optical loss, detector inefficiency and squeezing.
5. A benchmark dataset and methodology that other researchers can independently evaluate.

### Manuscript structure

1. Abstract.
2. Introduction.
3. Related Work.
4. Mathematical Background.
5. Framework Architecture.
6. Noise Modeling.
7. Benchmark Methodology.
8. Experimental Results.
9. Statistical and Numerical Validation.
10. Limitations.
11. Discussion.
12. Conclusion.
13. References.
14. Supplementary Materials.

### Potential publication destinations

- Quantum.
- Quantum Science and Technology.
- EPJ Quantum Technology.
- Journal of Open Source Software, for a software-focused contribution where its criteria are met.
- arXiv for preprint dissemination.

Journal suitability and acceptance are not guaranteed. The paper must satisfy the chosen venue's novelty, methodological and reporting standards.

---

# PART XII — DEVELOPMENT GOVERNANCE

## 34. Research Integrity

The following rules are mandatory.

1. Never invent experimental results.
2. Never fabricate benchmark numbers.
3. Never present simulator outputs as physical hardware measurements.
4. Never claim a new algorithm without reviewing related work.
5. Never claim quantum advantage without appropriate evidence.
6. Record unsuccessful experiments.
7. Record numerical approximation and truncation.
8. Document every mathematical convention.
9. Preserve raw experimental outputs.
10. Make the published research reproducible.

## 35. Company and Research Attribution

**Lead Developer:** Pinnasi Sivakumar  
**Role:** Quantum Application and Algorithm Developer  
**Project:** PhoBench-CV  
**Organization:** OJANVU Quantum Labs (developed with the support of OJANVU Quantum Labs)

The project retains a clear separation between independently publishable open-source contributions and proprietary company technologies.

---

# FINAL PROJECT OBJECTIVE

PhoBench-CV must become a scientifically validated, documented, extensible and independently reproducible Python framework.

Its first release must demonstrate that researchers can:

- Define a photonic quantum experiment.
- Configure physically meaningful noise models.
- Execute it through a supported simulation backend.
- Evaluate its output using mathematically defined metrics.
- Analyze parameter sensitivity.
- Produce reproducible reports.
- Re-run the experiment independently.

**The ultimate deliverable is not just a Python package. It is an open-source research contribution supported by verified mathematics, reproducible software and publishable scientific evidence.**
