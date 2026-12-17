# PhoBench-CV Implementation Status

Features are marked `[x]` only after implementation and passing tests.

## Phase 1: Core Experiment & Benchmark Definitions
- [x] `ExperimentConfiguration` & strict `ExperimentResult` schemas (`phobench.core`)
- [x] `Benchmark` definition & built-in photonic CV benchmarks (`phobench.benchmarks`)
- [x] `Experiment` class with `export()` and `import_results()` (`phobench.core.experiment`)

## Phase 2 & 3: Native Script Generation & Experiment Exporter
- [x] `TargetAdapter` interface & `AdapterCapabilities` (`phobench.adapters`)
- [x] `StrawberryFieldsAdapter` generating standalone native scripts (`phobench.adapters.strawberryfields`)
- [x] Experiment manifest, YAML config, and `README_RUN.md` export

## Phase 4: Experimental Result Importer
- [x] `ImportedResults` schema validation & provenance preservation (`phobench.importer`)

## Phase 5 & 6: Scientific Analysis & Reporting
- [x] `total_variation_distance`, `success_probability`, `execution_time` analysis (`phobench.analysis`)
- [x] HTML, JSON, and Markdown report export

## Physics & Metric Foundations
- [x] `GaussianState` & uncertainty-relation validation (`phobench.states`)
- [x] `OpticalLossChannel`, `PNRDetectorEfficiency`, `SingleModeSqueezing` (`phobench.noise`)
- [x] `pure_state_fidelity`, `density_matrix_fidelity`, `trace_distance`, `total_variation_distance` (`phobench.metrics`)
