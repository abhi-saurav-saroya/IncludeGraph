from pathlib import Path

from includegraph.graph import build_dependency_graph


def main():
    project_dir = Path(input("Enter absolute path of the project directory: "))

    graph = build_dependency_graph(project_dir)

    print("\nDependency Graph:\n")

    for file_path, dependencies in graph.items():
        print(f"\n{file_path}")

        for dependency in dependencies:
            print(f"  -> {dependency}")


if __name__ == "__main__":
    main()
