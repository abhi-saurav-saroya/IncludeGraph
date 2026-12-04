from pathlib import Path

from includegraph.graph import build_dependency_graph
from includegraph.helper import format_path


def main():
    project_dir = Path(input("Enter absolute path of the project directory: "))

    graph = build_dependency_graph(project_dir)

    print("\nDependency Graph:\n")

    for file_path, dependencies in graph.items():
        print(f"\n{format_path(file_path, project_dir)}")

        for dependency in dependencies:
            print(f"  -> {format_path(dependency, project_dir)}")


if __name__ == "__main__":
    main()
