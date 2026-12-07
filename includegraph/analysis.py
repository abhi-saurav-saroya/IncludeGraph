from pathlib import Path


def get_direct_dependencies(graph: dict[Path, list[Path]], file_path: Path) -> list[Path]:
    return graph.get(file_path, [])


def get_transitive_dependencies(graph: dict[Path, list[Path]], file_path: Path) -> list[Path]:
    visited = {file_path}
    dependencies = []
    stack = list(graph.get(file_path, []))

    while stack:
        current_file = stack.pop()

        if current_file in visited:
            continue

        visited.add(current_file)
        dependencies.append(current_file)

        stack.extend(graph.get(current_file, []))

    return dependencies



def get_direct_dependents(graph: dict[Path, list[Path]], file_path: Path) -> list[Path]:
    dependents = []

    for source_file, dependencies in graph.items():
        if file_path in dependencies:
            dependents.append(source_file)

    return dependents



def get_transitive_dependents(graph: dict[Path, list[Path]], file_path: Path) -> list[Path]:
    visited = {file_path}
    dependents = []
    stack = [file_path]

    while stack:
        current_file = stack.pop()

        for source_file, dependencies in graph.items():

            if current_file in dependencies:
                if source_file in visited:
                    continue

                visited.add(source_file)
                dependents.append(source_file)
                stack.append(source_file)

    return dependents