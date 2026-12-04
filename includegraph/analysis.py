from pathlib import Path


def get_direct_dependencies(graph: dict[Path, list[Path]], file_path: Path) -> list[Path]:
    return graph.get(file_path, [])
