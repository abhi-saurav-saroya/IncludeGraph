
import argparse
from pathlib import Path

from includegraph.graph import build_dependency_graph
from includegraph.statistics import get_dependency_statistics
from includegraph.analysis import (
    get_direct_dependencies,
    get_transitive_dependencies,
    get_direct_dependents,
    get_transitive_dependents,
)
from includegraph.helper import format_path


def analyze_project(project_dir: Path) -> None:
    graph = build_dependency_graph(project_dir)

    print("\nDependency Graph:\n")
    for file_path, dependencies in graph.items():
        print(f"\n{format_path(file_path, project_dir)}")

        for dependency in dependencies:
            print(f"  -> {format_path(dependency, project_dir)}")


def show_statistics(project_dir: Path) -> None:
    graph = build_dependency_graph(project_dir)
    statistics = get_dependency_statistics(graph)

    print("\nProject Statistics:\n")
    print(f"Total files: {statistics['total_files']}")
    print(f"Total dependencies: {statistics['total_dependencies']}")
    print(f"Files with dependencies: {statistics['files_with_dependencies']}")
    print(f"Files without dependencies: {statistics['files_without_dependencies']}")
    print(f"Maximum dependencies: {statistics['max_dependencies']}")


def resolve_target_file(project_dir: Path, file_path: Path) -> Path:
    project_dir = project_dir.resolve()

    if not file_path.is_absolute():
        file_path = project_dir / file_path

    file_path = file_path.resolve()

    if not file_path.is_relative_to(project_dir):
        raise ValueError("The target file must be inside the project directory.")

    if not file_path.is_file():
        raise ValueError(f"'{file_path}' is not a valid file.")

    return file_path


def display_file_analysis(title: str, direct_results: list[Path], transitive_results: list[Path], project_dir: Path) -> None:
    print(f"\n{title}:\n")

    print("Direct results:")
    if direct_results:
        for result in direct_results:
            print(f"  -> {format_path(result, project_dir)}")
    else:
        print("  None")

    print("\nTransitive results:")
    indirect_results = [
        result for result in transitive_results
        if result not in direct_results
    ]

    if indirect_results:
        for result in indirect_results:
            print(f"  -> {format_path(result, project_dir)}")
    else:
        print("  None")


def display_dependencies(project_dir: Path, file_path: Path) -> None:
    """Display direct and transitive dependencies of a target file."""

    project_dir = project_dir.resolve()
    file_path = resolve_target_file(project_dir, file_path)

    graph = build_dependency_graph(project_dir)

    if file_path not in graph:
        raise ValueError(
            f"'{format_path(file_path, project_dir)}' "
            "is not part of the discovered project files."
        )

    direct_dependencies = get_direct_dependencies(graph, file_path)
    transitive_dependencies = get_transitive_dependencies(graph, file_path)

    display_file_analysis(
        f"Dependencies of {format_path(file_path, project_dir)}",
        direct_dependencies,
        transitive_dependencies,
        project_dir,
    )


def display_dependents(project_dir: Path, file_path: Path) -> None:
    project_dir = project_dir.resolve()
    file_path = resolve_target_file(project_dir, file_path)

    graph = build_dependency_graph(project_dir)

    if file_path not in graph:
        raise ValueError(
            f"'{format_path(file_path, project_dir)}' "
            "is not part of the discovered project files."
        )

    direct_dependents = get_direct_dependents(graph, file_path)
    transitive_dependents = get_transitive_dependents(graph, file_path)

    display_file_analysis(
        f"Dependents of {format_path(file_path, project_dir)}",
        direct_dependents,
        transitive_dependents,
        project_dir,
    )


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="includegraph",
        description="Analyze C++ include dependencies and build dependency graphs."
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Analyze command
    analyze_parser = subparsers.add_parser(
        "analyze",
        help="Build and display the dependency graph of a C++ project."
    )

    analyze_parser.add_argument(
        "project_dir",
        type=Path,
        help="Path to the C++ project directory."
    )

    # Stats command
    stats_parser = subparsers.add_parser(
        "stats",
        help="Display statistics about a C++ project."
    )

    stats_parser.add_argument(
        "project_dir",
        type=Path,
        help="Path to the C++ project directory."
    )

    # Dependencies command
    dependencies_parser = subparsers.add_parser(
        "dependencies",
        help="Display dependencies of a target file."
    )

    dependencies_parser.add_argument(
        "project_dir",
        type=Path,
        help="Path to the C++ project directory."
    )

    dependencies_parser.add_argument(
        "file_path",
        type=Path,
        help="Path to the target file, relative to the project directory."
    )

    # Dependents command
    dependents_parser = subparsers.add_parser(
        "dependents",
        help="Display files that depend on a target file."
    )

    dependents_parser.add_argument(
        "project_dir",
        type=Path,
        help="Path to the C++ project directory."
    )

    dependents_parser.add_argument(
        "file_path",
        type=Path,
        help="Path to the target file, relative to the project directory."
    )

    return parser


def main() -> None:
    parser = create_parser()
    args = parser.parse_args()

    if not args.project_dir.is_dir():
        parser.error(f"'{args.project_dir}' is not a valid project directory.")

    try:
        if args.command == "analyze":
            analyze_project(args.project_dir)

        elif args.command == "stats":
            show_statistics(args.project_dir)

        elif args.command == "dependencies":
            display_dependencies(args.project_dir, args.file_path)

        elif args.command == "dependents":
            display_dependents(args.project_dir, args.file_path)

    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()