import argparse
from pathlib import Path

from includegraph.graph import build_dependency_graph
from includegraph.statistics import get_dependency_statistics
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

    return parser


def main() -> None:
    """Main entry point for the IncludeGraph CLI."""

    parser = create_parser()
    args = parser.parse_args()

    if not args.project_dir.is_dir():
        parser.error(f"'{args.project_dir}' is not a valid project directory.")

    if args.command == "analyze":
        analyze_project(args.project_dir)
    elif args.command == "stats":
        show_statistics(args.project_dir)
