from pathlib import Path


def get_unresolved_includes(unresolved_includes: dict[Path, list[str]]) -> dict[Path, list[str]]:
    return {
        file_path: includes
        for file_path, includes in unresolved_includes.items()
        if includes
    }