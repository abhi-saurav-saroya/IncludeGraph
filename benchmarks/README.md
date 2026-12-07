
# IncludeGraph - Performance Benchmarks

## Overview

This directory contains performance benchmarks for IncludeGraph.

The benchmarks evaluate how efficiently IncludeGraph discovers C++ files, extracts include directives, resolves dependencies, and constructs dependency graphs across projects of different sizes.

Synthetic C++ projects are generated automatically to provide controlled and reproducible workloads.

## Running the Benchmarks

Run the benchmark from the root directory of the IncludeGraph project:

```bash
python -m benchmarks.benchmark_performance
```

The benchmark uses Python's standard library and requires no additional dependencies.

## Benchmark Configuration

The current benchmark tests three project sizes:

| Generated Headers | Generated Source Files | Total Files |
|---:|---:|---:|
| 100 | 100 | 200 |
| 1,000 | 1,000 | 2,000 |
| 5,000 | 5,000 | 10,000 |

Each generated source file includes its corresponding header.

Each header, except the first, includes the preceding header, forming a dependency chain.

Each benchmark configuration is executed three times, and the median execution time is reported.

## Benchmark Results

The following results were recorded on the development machine.

| Total Files | Dependencies Found | Unresolved Includes | Median Execution Time |
|---:|---:|---:|---:|
| 200 | 199 | 0 | 0.0358 s |
| 2,000 | 1,999 | 0 | 0.2109 s |
| 10,000 | 9,999 | 0 | 1.0309 s |

### Performance Observations

- IncludeGraph successfully processed all tested project sizes.
- All generated dependencies were resolved successfully.
- No unresolved includes were reported.
- The 10,000-file project was analyzed in approximately 1.03 seconds.

These measurements provide an initial performance baseline for future optimization and regression comparisons.

## Measurement Methodology

Execution time is measured using Python's `time.perf_counter()`.

Project generation takes place outside the timed section, ensuring that the measurements focus on IncludeGraph's analysis rather than synthetic file creation.

Each configuration is executed multiple times, with the median used as the reported result.

Repeated runs may benefit from operating-system filesystem caching. Consequently, these results primarily represent warm-cache performance rather than cold-cache performance.

## Current Limitations

The current benchmark uses a relatively simple dependency structure:

- One include directory.
- One include directive per generated source file.
- At most one include directive per generated header.
- A linear header dependency chain.
- No deliberately generated unresolved includes or circular dependencies.

Therefore, these results should not be interpreted as a complete measure of performance across all possible C++ project structures.

## Future Improvements

Potential extensions to the benchmark suite include:

- Multiple include directories.
- Multiple include directives per file.
- Larger and more complex dependency graphs.
- Unresolved include scenarios.
- Circular dependency scenarios.
- Separate measurements for discovery, parsing, resolution, and graph construction.
- Memory usage measurements.
- Cold-cache versus warm-cache comparisons.

## Notes

These benchmarks are intended for performance evaluation, not correctness testing.

Functional correctness is verified separately through the project's automated test suite.
