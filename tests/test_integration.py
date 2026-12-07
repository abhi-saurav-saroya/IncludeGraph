import tempfile
import unittest
from pathlib import Path

from includegraph.graph import (
    build_dependency_graph,
    build_dependency_graph_with_report,
)
from includegraph.statistics import get_dependency_statistics
from includegraph.reporting import get_unresolved_includes
from includegraph.cycles import find_cycles
from includegraph.validation import validate_graph


class TestIncludeGraphIntegration(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.project_dir = Path(self.temp_dir.name)

        self.src_dir = self.project_dir / "src"
        self.include_dir = self.project_dir / "include"

        self.src_dir.mkdir()
        self.include_dir.mkdir()

        self.create_project_files()

    def tearDown(self):
        self.temp_dir.cleanup()

    def create_project_files(self):
        # Source files
        (self.src_dir / "main.cpp").write_text(
            '#include "engine.hpp"\n'
            '#include "missing.hpp"\n'
        )

        (self.src_dir / "engine.cpp").write_text(
            '#include "engine.hpp"\n'
        )

        # Header files
        (self.include_dir / "engine.hpp").write_text(
            '#include "board.hpp"\n'
        )

        (self.include_dir / "board.hpp").write_text(
            '#include "utils.hpp"\n'
        )

        (self.include_dir / "utils.hpp").write_text(
            "// Utility functions\n"
        )

        # Circular dependency
        (self.include_dir / "cycle_a.hpp").write_text(
            '#include "cycle_b.hpp"\n'
        )

        (self.include_dir / "cycle_b.hpp").write_text(
            '#include "cycle_a.hpp"\n'
        )

    def test_builds_expected_dependency_graph(self):
        graph, unresolved = build_dependency_graph_with_report(self.project_dir)

        expected_graph = {
            self.src_dir / "main.cpp": [
                self.include_dir / "engine.hpp"
            ],
            self.src_dir / "engine.cpp": [
                self.include_dir / "engine.hpp"
            ],
            self.include_dir / "engine.hpp": [
                self.include_dir / "board.hpp"
            ],
            self.include_dir / "board.hpp": [
                self.include_dir / "utils.hpp"
            ],
            self.include_dir / "utils.hpp": [],
            self.include_dir / "cycle_a.hpp": [
                self.include_dir / "cycle_b.hpp"
            ],
            self.include_dir / "cycle_b.hpp": [
                self.include_dir / "cycle_a.hpp"
            ],
        }

        self.assertEqual(graph, expected_graph)

        self.assertEqual(
            unresolved,
            {
                self.src_dir / "main.cpp": ["missing.hpp"]
            }
        )

    def test_reports_unresolved_includes(self):
        _, unresolved = build_dependency_graph_with_report(self.project_dir)
        result = get_unresolved_includes(unresolved)

        self.assertEqual(
            result,
            {
                self.src_dir / "main.cpp": ["missing.hpp"]
            }
        )

    def test_builds_graph_without_report(self):
        graph = build_dependency_graph(self.project_dir)
        expected_dependency = self.include_dir / "engine.hpp"

        self.assertEqual(
            graph[self.src_dir / "main.cpp"],
            [expected_dependency]
        )

        self.assertEqual(
            graph[self.include_dir / "utils.hpp"],
            []
        )

    def test_dependency_statistics(self):
        graph, _ = build_dependency_graph_with_report(self.project_dir)

        statistics = get_dependency_statistics(graph)

        self.assertEqual(statistics["total_files"], 7)
        self.assertEqual(statistics["total_dependencies"], 6)
        self.assertEqual(statistics["files_without_dependencies"], 1)
        self.assertEqual(statistics["files_with_dependencies"], 6)
        self.assertEqual(statistics["max_dependencies"], 1)

    def test_detects_circular_dependencies(self):
        graph, _ = build_dependency_graph_with_report(self.project_dir)
        cycles = find_cycles(graph)

        self.assertEqual(len(cycles), 1)

        expected_cycle_nodes = {
            self.include_dir / "cycle_a.hpp",
            self.include_dir / "cycle_b.hpp",
        }

        self.assertEqual(set(cycles[0][:-1]), expected_cycle_nodes)
        self.assertEqual(cycles[0][0], cycles[0][-1])

    def test_generated_graph_passes_validation(self):
        graph, _ = build_dependency_graph_with_report(self.project_dir)

        errors = validate_graph(graph)
        self.assertEqual(errors, [])

    def test_unresolved_includes_do_not_affect_graph_validation(self):
        graph, unresolved = build_dependency_graph_with_report(self.project_dir)
        self.assertTrue(unresolved)

        errors = validate_graph(graph)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()