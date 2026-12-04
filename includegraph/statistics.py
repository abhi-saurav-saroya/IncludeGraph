from pathlib import Path

def get_dependency_statistics(graph: dict[Path, list[Path]]) -> dict[str, int]:

    total_files = len(graph)

    total_dependencies = sum(len(dependencies) for dependencies in graph.values())

    files_without_dependencies = sum(1 for dependencies in graph.values() if not dependencies)

    files_with_dependencies = total_files - files_without_dependencies

    most_dependencies = max((len(dependencies) for dependencies in graph.values()), default=0)

    return {
        "total_files": total_files,
        "total_dependencies": total_dependencies,
        "files_without_dependencies": files_without_dependencies,
        "files_with_dependencies": files_with_dependencies,
        "max_dependencies": most_dependencies,
    }
