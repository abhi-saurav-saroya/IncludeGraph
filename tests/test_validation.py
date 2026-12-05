import unittest
from pathlib import Path

from includegraph.validation import validate_graph


class TestValidateGraph(unittest.TestCase):
    def test_valid_graph(self):
        graph = {
            Path("main.cpp"): [
                Path("engine.hpp"),
                Path("utils.hpp"),
            ],
            Path("engine.hpp"): [
                Path("utils.hpp"),
            ],
            Path("utils.hpp"): [],
        }

        self.assertEqual(validate_graph(graph), [])

    def test_empty_graph(self):
        graph = {}

        self.assertEqual(validate_graph(graph), [])

    def test_invalid_graph_type(self):
        graph = [
            (Path("main.cpp"), [Path("engine.hpp")])
        ]

        errors = validate_graph(graph)

        self.assertEqual(len(errors), 1)
        self.assertIn("dictionary", errors[0])

    def test_invalid_node_type(self):
        graph = {
            "main.cpp": [Path("engine.hpp")],
        }

        errors = validate_graph(graph)

        self.assertEqual(len(errors), 1)
        self.assertIn("Path objects", errors[0])

    def test_invalid_dependency_list_type(self):
        graph = {
            Path("main.cpp"): Path("engine.hpp"),
        }

        errors = validate_graph(graph)

        self.assertEqual(len(errors), 1)
        self.assertIn("list", errors[0])

    def test_invalid_dependency_type(self):
        graph = {
            Path("main.cpp"): ["engine.hpp"],
        }

        errors = validate_graph(graph)

        self.assertEqual(len(errors), 1)
        self.assertIn("Path objects", errors[0])

    def test_duplicate_dependencies(self):
        graph = {
            Path("main.cpp"): [
                Path("engine.hpp"),
                Path("engine.hpp"),
            ],
        }

        errors = validate_graph(graph)

        self.assertEqual(len(errors), 1)
        self.assertIn("Duplicate dependency", errors[0])

    def test_multiple_validation_errors(self):
        graph = {
            "main.cpp": [Path("engine.hpp")],
            Path("engine.cpp"): "engine.hpp",
            Path("utils.cpp"): ["utils.hpp"],
        }

        errors = validate_graph(graph)

        self.assertEqual(len(errors), 3)

    def test_cyclic_graph_is_structurally_valid(self):
        graph = {
            Path("A.hpp"): [Path("B.hpp")],
            Path("B.hpp"): [Path("C.hpp")],
            Path("C.hpp"): [Path("A.hpp")],
        }

        self.assertEqual(validate_graph(graph), [])

    def test_missing_dependency_key_is_valid(self):
        graph = {
            Path("main.cpp"): [Path("engine.hpp")],
        }

        self.assertEqual(validate_graph(graph), [])

    def test_does_not_modify_original_graph(self):
        graph = {
            Path("main.cpp"): [
                Path("engine.hpp"),
                Path("engine.hpp"),
            ],
        }

        original = {
            file_path: dependencies.copy()
            for file_path, dependencies in graph.items()
        }

        validate_graph(graph)

        self.assertEqual(graph, original)


if __name__ == "__main__":
    unittest.main()
