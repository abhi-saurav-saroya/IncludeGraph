import unittest

from includegraph.statistics import get_dependency_statistics


class TestGetDependencyStatistics(unittest.TestCase):
    def test_basic_statistics(self):
        graph = {
            "main.cpp": {"engine.hpp", "utils.hpp"},
            "engine.hpp": {"utils.hpp"},
            "utils.hpp": set(),
        }

        result = get_dependency_statistics(graph)

        self.assertEqual(result["total_files"], 3)
        self.assertEqual(result["total_dependencies"], 3)
        self.assertEqual(result["files_without_dependencies"], 1)
        self.assertEqual(result["files_with_dependencies"], 2)
        self.assertEqual(result["max_dependencies"], 2)

    def test_empty_graph(self):
        graph = {}

        result = get_dependency_statistics(graph)

        self.assertEqual(result["total_files"], 0)
        self.assertEqual(result["total_dependencies"], 0)
        self.assertEqual(result["files_without_dependencies"], 0)
        self.assertEqual(result["files_with_dependencies"], 0)
        self.assertEqual(result["max_dependencies"], 0)

    def test_graph_with_no_dependencies(self):
        graph = {
            "main.cpp": set(),
            "engine.hpp": set(),
            "utils.hpp": set(),
        }

        result = get_dependency_statistics(graph)

        self.assertEqual(result["total_files"], 3)
        self.assertEqual(result["total_dependencies"], 0)
        self.assertEqual(result["files_without_dependencies"], 3)
        self.assertEqual(result["files_with_dependencies"], 0)
        self.assertEqual(result["max_dependencies"], 0)

    def test_single_file_with_multiple_dependencies(self):
        graph = {
            "main.cpp": {"engine.hpp", "utils.hpp", "config.hpp"},
            "engine.hpp": set(),
            "utils.hpp": set(),
            "config.hpp": set(),
        }

        result = get_dependency_statistics(graph)

        self.assertEqual(result["total_files"], 4)
        self.assertEqual(result["total_dependencies"], 3)
        self.assertEqual(result["files_without_dependencies"], 3)
        self.assertEqual(result["files_with_dependencies"], 1)
        self.assertEqual(result["max_dependencies"], 3)


if __name__ == "__main__":
    unittest.main()