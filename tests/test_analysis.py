
import unittest
from pathlib import Path

from includegraph.analysis import get_direct_dependencies


class TestGetDirectDependencies(unittest.TestCase):
    def setUp(self):
        self.main_file = Path("main.cpp")
        self.header_a = Path("A.hpp")
        self.header_b = Path("B.hpp")
        self.common_header = Path("common.hpp")

        self.graph = {
            self.main_file: [self.header_a, self.header_b],
            self.header_a: [self.common_header],
            self.header_b: [self.common_header],
            self.common_header: [],
        }

    def test_returns_direct_dependencies(self):
        result = get_direct_dependencies(
            self.graph,
            self.main_file,
        )

        self.assertEqual(result, [self.header_a, self.header_b])

    def test_does_not_return_transitive_dependencies(self):
        result = get_direct_dependencies(
            self.graph,
            self.main_file,
        )

        self.assertNotIn(self.common_header, result)

    def test_returns_empty_list_for_file_without_dependencies(self):
        result = get_direct_dependencies(
            self.graph,
            self.common_header,
        )

        self.assertEqual(result, [])

    def test_returns_empty_list_for_unknown_file(self):
        unknown_file = Path("unknown.hpp")

        result = get_direct_dependencies(
            self.graph,
            unknown_file,
        )

        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()