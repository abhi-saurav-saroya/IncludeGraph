import unittest
from pathlib import Path

from includegraph.analysis import (
    get_direct_dependencies,
    get_transitive_dependencies,
)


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


class TestGetTransitiveDependencies(unittest.TestCase):
    def setUp(self):
        self.main_file = Path("main.cpp")
        self.header_a = Path("A.hpp")
        self.header_b = Path("B.hpp")
        self.header_c = Path("C.hpp")
        self.common_header = Path("common.hpp")
        self.unknown_file = Path("unknown.hpp")

        self.graph = {
            self.main_file: [self.header_a, self.header_b],
            self.header_a: [self.header_c],
            self.header_b: [self.common_header],
            self.header_c: [self.common_header],
            self.common_header: [],
        }

    def test_returns_direct_and_indirect_dependencies(self):
        result = get_transitive_dependencies(
            self.graph,
            self.main_file,
        )

        self.assertCountEqual(
            result,
            [
                self.header_a,
                self.header_b,
                self.header_c,
                self.common_header,
            ]
        )

    def test_does_not_return_duplicate_dependencies(self):
        result = get_transitive_dependencies(
            self.graph,
            self.main_file,
        )

        self.assertEqual(len(result), len(set(result)))

    def test_returns_empty_list_for_file_without_dependencies(self):
        result = get_transitive_dependencies(
            self.graph,
            self.common_header,
        )

        self.assertEqual(result, [])

    def test_returns_empty_list_for_unknown_file(self):
        result = get_transitive_dependencies(
            self.graph,
            self.unknown_file,
        )

        self.assertEqual(result, [])

    def test_does_not_include_original_file(self):
        result = get_transitive_dependencies(
            self.graph,
            self.main_file,
        )

        self.assertNotIn(self.main_file, result)

    def test_handles_circular_dependencies(self):
        circular_graph = {
            self.main_file: [self.header_a],
            self.header_a: [self.header_b],
            self.header_b: [self.main_file],
        }

        result = get_transitive_dependencies(
            circular_graph,
            self.main_file,
        )

        self.assertCountEqual(
            result,
            [self.header_a, self.header_b],
        )

    def test_handles_self_referencing_dependency(self):
        self_referencing_graph = {
            self.main_file: [self.main_file],
        }

        result = get_transitive_dependencies(
            self_referencing_graph,
            self.main_file,
        )

        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()