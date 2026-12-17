# PhoBench-CV: Complete End-to-End Technical & Research Guide

**Package:** `phobench-cv` (`import phobench`)  
**Version:** `0.1.2`  
**License:** Apache License 2.0  
**Repository:** [https://github.com/sivakumarpinnasi/Phobench-cv](https://github.com/sivakumarpinnasi/Phobench-cv)  
**Lead Developer:** Pinnasi Sivakumar (Quantum Application and Algorithm Developer)  
**Organization:** OJANVU Quantum Labs (developed with the support of OJANVU Quantum Labs)

---

## 1. Why PhoBench-CV Was Developed

Quantum computing researchers—especially in continuous-variable (CV) photonic quantum computing—face three recurring problems:

1. **Fragmented workflows:** Benchmark scripts are often written as one-off, non-reproducible files tied to a single simulator or vendor SDK.
2. **Inconsistent physical conventions:** Different teams use different quadrature normalizations, fidelity definitions, and noise-channel assumptions.
3. **Simulator vs. hardware confusion:** Many benchmarking tools embed their own simulators, blurring the boundary between simulated estimates and real quantum hardware measurements.

**PhoBench-CV solves this by strictly separating experiment preparation and scientific analysis from hardware execution:**

- **No internal quantum simulator.**
- **No synthetic or fake hardware results.**
- **No mandatory cloud credentials to install or use the core library.**

> **PhoBench-CV prepares the experiments. Your quantum computer executes them. PhoBench-CV analyzes the real execution results.**

---

## 2. End-to-End Architecture

```text
1. Select Benchmark        Benchmark.load("bell_sampling" | "photonic_sampling" | ...)
         │
2. Configure Experiment    Experiment(name=..., benchmark=..., shots=1000, seed=42)
         │
3. Export Native Script    experiment.export(target="ojanvu" | "perceval" | "piquasso" | ...)
         │                 ──► Writes run_experiment.py, manifest.json, config.yaml, README_RUN.md
         ▼
4. External QPU / QCS      You execute run_experiment.py in your own environment with your API key
         │                 ──► Produces results.json
         ▼
5. Import & Validate       results = experiment.import_results("results.json")
         │
6. Analyze & Report        analysis = results.analyze(metrics=[...])
                           analysis.export(format="html" | "json" | "markdown", output_dir=...)
```

---

## 3. Installation

### Standard Installation (Zero Quantum SDKs Required)
```powershell
pip install phobench-cv
```
This installs only lightweight scientific Python dependencies (`numpy`, `scipy`, `pydantic`, `pyyaml`, `pandas`, `matplotlib`, `typer`, `rich`).

### Installing Your Target Hardware SDK
Install **only** the single SDK for the quantum computer you have access to:
- **Ojanvu Quantum Cloud:** `pip install ojanvu`
- **Quandela Perceval:** `pip install perceval-quandela`
- **Piquasso:** `pip install piquasso`
- **IBM Quantum (Qiskit):** `pip install qiskit qiskit-ibm-runtime`
- **Amazon Braket:** `pip install amazon-braket-sdk`
- **Strawberry Fields:** `pip install strawberryfields`

---

## 4. Built-in Benchmarks (`phobench.benchmarks`)

PhoBench-CV distinguishes **native CV photonic** benchmarks from **cross-platform** benchmarks to prevent misleading comparisons across incompatible hardware architectures:

| Benchmark | Architecture | Modes | Operations | Measurement |
|---|---|---|---|---|
| `photonic_sampling` | `native_cv` | 2 | `squeezing`, `beamsplitter` | `fock` |
| `gaussian_squeezing` | `native_cv` | 1 | `squeezing` | `homodyne` |
| `two_mode_interference` | `native_cv` | 2 | `squeezing`, `phase_shift`, `beamsplitter` | `fock` |
| `linear_interference` | `native_cv` | 2 | `beamsplitter` | `fock` |
| `hong_ou_mandel` | `native_cv` | 2 | `beamsplitter` | `fock` |
| `coherent_displacement` | `native_cv` | 1 | `displacement` | `homodyne` |
| `cat_state_prep` | `native_cv` | 1 | `squeezing`, `displacement` | `fock` |
| `bell_sampling` | `cross_platform` | 2 | `hadamard`, `cnot` | `computational_basis` |
| `ghz_sampling` | `cross_platform` | 3 | `hadamard`, `cnot` | `computational_basis` |

---

## 5. Universal Export Adapters (`phobench.adapters`)

Every adapter implements `TargetAdapter` (`capabilities()`, `validate_compatibility()`, `generate_script()`):

| Target | SDK / Platform | Supported Operations | Supported Measurements |
|---|---|---|---|
| `ojanvu` | Ojanvu Quantum Cloud (`cloud.ojanvu.com`) | `hadamard`, `cnot`, `rz` (OpenQASM 2.0) | `computational_basis` |
| `strawberryfields` | Xanadu Strawberry Fields | `squeezing`, `beamsplitter`, `phase_shift`, `displacement` | `fock`, `homodyne`, `heterodyne` |
| `piquasso` | Piquasso | `squeezing`, `beamsplitter`, `phase_shift`, `displacement` | `fock`, `homodyne`, `heterodyne` |
| `perceval` | Quandela Perceval | `beamsplitter`, `phase_shift` | `fock` |
| `qiskit` | IBM Quantum (`qiskit-ibm-runtime`) | `hadamard`, `cnot`, `rz` | `computational_basis` |
| `braket` | Amazon Braket | `hadamard`, `cnot`, `rz` | `computational_basis` |

Incompatible combinations (such as exporting `photonic_sampling` to `qiskit` or `perceval`) raise `UnsupportedOperationError` rather than silently approximating.

---

## 6. End-to-End Usage Example (Ojanvu Quantum Cloud)

```python
from phobench import Benchmark, Experiment

# 1. Load benchmark
benchmark = Benchmark.load("bell_sampling")

# 2. Configure experiment
experiment = Experiment(
    name="ojanvu_bell_verification",
    benchmark=benchmark,
    shots=1000,
    seed=42,
)

# 3. Export native execution script, manifest, and YAML config
experiment.export(target="ojanvu", output_dir="./ojanvu_experiment")
```

Run the exported script using your own API key:
```powershell
cd ojanvu_experiment
$env:OJANVU_API_KEY = "<YOUR_API_KEY>"
python run_experiment.py
```

Import the real `results.json`, analyze, and export a report:
```python
results = experiment.import_results("./ojanvu_experiment/results.json")
analysis = results.analyze(
    metrics=["success_probability", "total_variation_distance", "execution_time"]
)
analysis.export(format="html", output_dir="./benchmark_report")
```

---

## 7. Mathematical Foundations (`phobench.states`, `phobench.noise`, `phobench.metrics`)

### Quadrature Convention & Gaussian States
- Standard $\hbar = 1$ convention: $x = (a + a^\dagger)/\sqrt{2}$, $p = (a - a^\dagger)/(i\sqrt{2})$, $[x, p] = i$, $V_{\text{vac}} = \frac{1}{2} I$.
- `GaussianState(d, V)` validates symmetry $V = V^T$ and the Robertson–Schrödinger uncertainty relation $V + \frac{i}{2}\Omega \ge 0$.

### Physical Noise & Squeezing Channels
- **Pure-loss channel (`OpticalLossChannel`):** $d_{\text{out}} = \sqrt{\eta}\, d_{\text{in}}$, $V_{\text{out}} = \eta V_{\text{in}} + (1 - \eta) V_{\text{vac}}$ for $0 \le \eta \le 1$.
- **PNR detector efficiency (`PNRDetectorEfficiency`):** $P(m \mid n, \eta) = \binom{n}{m} \eta^m (1-\eta)^{n-m}$.
- **Single-mode squeezing (`SingleModeSqueezing`):** $\text{Var}(x) = \frac{1}{2} e^{-2r}$, $\text{Var}(p) = \frac{1}{2} e^{2r}$ for $\phi = 0$.

### Metrics
- **Pure-state fidelity:** $F(\psi, \phi) = |\langle \psi | \phi \rangle|^2$
- **Squared Uhlmann fidelity:** $F(\rho, \sigma) = \left[\text{Tr}\sqrt{\sqrt{\rho}\sigma\sqrt{\rho}}\right]^2$
- **Trace distance:** $D(\rho, \sigma) = \frac{1}{2}\text{Tr}|\rho - \sigma|$
- **Total variation distance:** $\text{TV}(P, Q) = \frac{1}{2}\sum_x |P(x) - Q(x)|$

---

## 8. CLI Reference (`phobench.cli`)

```powershell
phobench info
phobench backends
phobench validate ./ojanvu_experiment/config.yaml
```

---

## 9. Validation & Live Hardware Execution

- **Automated Test Suite:** `python -m pytest` — **28/28 tests passing** on CPU (`test_core.py`, `test_physics_validation.py`, `test_metrics_and_backends.py`, `test_workflow.py`, `test_adapters.py`).
- **Live Hardware Execution:** Verified on **Ojanvu Quantum Cloud** (`bell_sampling` and `ghz_sampling`) and **Quandela Perceval** (`hong_ou_mandel` and `linear_interference`).

---

## 10. Research References

See [RESEARCH_REFERENCES.md](../RESEARCH_REFERENCES.md) for the peer-reviewed literature guiding PhoBench-CV's photonic validation, detector binning, and CV characterization modules.

---

## 11. Credits & License

- **Lead Developer:** Pinnasi Sivakumar (Quantum Application and Algorithm Developer)
- **Organization:** OJANVU Quantum Labs (developed with the support of OJANVU Quantum Labs)
- **License:** Apache License 2.0 ([LICENSE](../LICENSE))
