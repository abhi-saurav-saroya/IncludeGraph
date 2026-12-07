
import tempfile
import time
import statistics
from pathlib import Path

from includegraph.graph import build_dependency_graph_with_report


def generate_test_project(project_dir: Path, number_of_files: int) -> None:

    include_dir = project_dir / "include"
    source_dir = project_dir / "src"

    include_dir.mkdir(parents=True)
    source_dir.mkdir(parents=True)

    for i in range(number_of_files):

        header_path = include_dir / f"header_{i}.hpp"
        source_path = source_dir / f"source_{i}.cpp"

        # Create header file.
        if i > 0:
            header_content = f'#include "header_{i - 1}.hpp"\n'
        else:
            header_content = ""

        header_path.write_text(
            header_content,
            encoding="utf-8",
        )
        
        source_content = f'#include "header_{i}.hpp"\n'

        source_path.write_text(
            source_content,
            encoding="utf-8",
        )


def benchmark_project(number_of_files: int, runs: int = 3) -> None:
    with tempfile.TemporaryDirectory() as temp_dir:

        project_dir = Path(temp_dir)

        print(f"\nGenerating project with {number_of_files} files...")

        generate_test_project(project_dir, number_of_files)

        execution_times = []

        for run in range(runs):
            start = time.perf_counter()
            graph, unresolved = build_dependency_graph_with_report(project_dir)
            end = time.perf_counter()

            elapsed = end - start
            execution_times.append(elapsed)

            print(f"Run {run + 1}: {elapsed:.4f} seconds")

        median_time = statistics.median(execution_times)

        total_files = len(graph)
        total_dependencies = sum(len(dependencies) for dependencies in graph.values())
        total_unresolved = sum(len(includes) for includes in unresolved.values())

        print("\nResults:")
        print(f"Files discovered:      {total_files}")
        print(f"Dependencies found:     {total_dependencies}")
        print(f"Unresolved includes:    {total_unresolved}")
        print(f"Median execution time:  {median_time:.4f} seconds")


def main() -> None:

    print("=" * 45)
    print("       IncludeGraph Performance Test")
    print("=" * 45)

    test_sizes = [100, 1000, 5000]

    for size in test_sizes:
        benchmark_project(size)


if __name__ == "__main__":
    main()