from pathlib import Path

from includegraph.discovery import discover_cpp_files, discover_include_dirs
from includegraph.parser import extract_includes
from includegraph.resolver import resolve_include


def build_dependency_graph_with_report(project_dir: Path) -> tuple[dict[Path, list[Path]], dict[Path, list[str]]]:
    source_files = discover_cpp_files(project_dir)
    include_dirs = discover_include_dirs(project_dir)

    graph = {}
    unresolved_includes = {}

    for file_path in source_files:
        graph[file_path] = []
        unresolved_includes[file_path] = []

        includes = extract_includes(file_path)

        for include in includes:
            resolved_path = resolve_include(
                file_path,
                include,
                include_dirs,
            )

            if resolved_path is not None:
                graph[file_path].append(resolved_path)
            else:
                unresolved_includes[file_path].append(include)

        if not unresolved_includes[file_path]:
            del unresolved_includes[file_path]

    return graph, unresolved_includes


def build_dependency_graph(project_dir: Path) -> dict[Path, list[Path]]:
    graph, _ = build_dependency_graph_with_report(project_dir)

    return graph