# PhoBench-CV User & Developer Guide

## 1. Purpose & Design Philosophy

PhoBench-CV is a **hardware-independent** benchmarking framework. It does not simulate quantum circuits or execute jobs on your behalf. Instead, it:

1. Standardizes benchmark definitions (`Benchmark`).
2. Exports clean, auditable native SDK scripts (`Experiment.export`).
3. Validates and analyzes real hardware outputs (`Experiment.import_results` → `ImportedResults.analyze`).
4. Produces reproducible reports (`AnalysisResult.export`).

---

## 2. Built-in Benchmarks

| Name | Architecture | Modes | Operations | Measurement |
|---|---|---|---|---|
| `photonic_sampling` | `native_cv` | 2 | `squeezing`, `beamsplitter` | `fock` |
| `gaussian_squeezing` | `native_cv` | 1 | `squeezing` | `homodyne` |
| `two_mode_interference` | `native_cv` | 2 | `squeezing`, `phase_shift`, `beamsplitter` | `fock` |
| `linear_interference` | `native_cv` | 2 | `beamsplitter` | `fock` |
| `bell_sampling` | `cross_platform` | 2 | `hadamard`, `cnot` | `computational_basis` |

---

## 3. Anatomy of an Exported Script (`run_experiment.py`)

Every exported `run_experiment.py` follows the same contract:

1. Imports the target SDK (`ojanvu`, `strawberryfields`, `piquasso`, `perceval`, `qiskit`, or `braket`).
2. Builds the exact circuit defined by the `Benchmark` and `parameters`.
3. Executes with the configured `shots` using your own environment/credentials.
4. Writes `results.json` with:
   - `experiment_id`
   - `benchmark`
   - `target`
   - `shots`
   - `execution_time_s`
   - `counts` (mapping outcome strings to integer counts)

---

## 4. Writing a Custom Adapter

To add support for another quantum computer or internal QCS:

1. Subclass `TargetAdapter` from `phobench.adapters.base`.
2. Implement `capabilities()`, `validate_compatibility(benchmark)`, and `generate_script(...)`.
3. Register an instance in `src/phobench/adapters/__init__.py`.

---

## 5. Running Tests

```powershell
python -m pytest
```

All unit, physics, adapter, and end-to-end workflow tests run on CPU with zero external quantum SDKs required.
