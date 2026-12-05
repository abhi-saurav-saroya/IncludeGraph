from pathlib import Path


def validate_graph(graph: dict[Path, list[Path]]) -> list[str]:
    errors = []

    if not isinstance(graph, dict):
        return ["Graph must be a dictionary."]

    for file_path, dependencies in graph.items():

        if not isinstance(file_path, Path):
            errors.append(
                f"Invalid graph node: {file_path!r}. "
                "Node keys must be Path objects."
            )
            continue

        if not isinstance(dependencies, list):
            errors.append(
                f"Invalid dependency list for '{file_path}'. "
                "Dependencies must be stored in a list."
            )
            continue

        seen_dependencies = set()

        for dependency in dependencies:

            if not isinstance(dependency, Path):
                errors.append(
                    f"Invalid dependency '{dependency!r}' "
                    f"for '{file_path}'. "
                    "Dependencies must be Path objects."
                )
                continue

            if dependency in seen_dependencies:
                errors.append(
                    f"Duplicate dependency '{dependency}' "
                    f"found in '{file_path}'."
                )
            else:
                seen_dependencies.add(dependency)

    return errors