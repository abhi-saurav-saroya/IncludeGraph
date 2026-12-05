from pathlib import Path


def find_cycles(graph: dict[Path, list[Path]]) -> list[list[Path]]:
    visited = set()
    recursion_stack = []
    stack_positions = {}
    cycles = []
    discovered_cycles = set()

    def dfs(node: Path) -> None:
        visited.add(node)
        stack_positions[node] = len(recursion_stack)
        recursion_stack.append(node)

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                dfs(neighbor)

            elif neighbor in stack_positions:
                cycle = recursion_stack[stack_positions[neighbor]:]
                cycle.append(neighbor)

                # Normalize the cycle to avoid duplicate reports
                cycle_nodes = cycle[:-1]
                rotations = [
                    tuple(cycle_nodes[i:] + cycle_nodes[:i])
                    for i in range(len(cycle_nodes))
                ]

                canonical_cycle = min(rotations)

                if canonical_cycle not in discovered_cycles:
                    discovered_cycles.add(canonical_cycle)
                    cycles.append(cycle)

        recursion_stack.pop()
        del stack_positions[node]

    # Include nodes that appear only as dependency targets
    all_nodes = set(graph)

    for dependencies in graph.values():
        all_nodes.update(dependencies)

    for node in all_nodes:
        if node not in visited:
            dfs(node)

    return cycles