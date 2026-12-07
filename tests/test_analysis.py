import unittest
from pathlib import Path

from includegraph.analysis import (
    get_direct_dependencies,
    get_transitive_dependencies,
    get_direct_dependents,
    get_transitive_dependents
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


class TestGetDependents(unittest.TestCase):

    def setUp(self):
        self.main_file = Path("main.cpp")
        self.other_file = Path("other.cpp")

        self.header_a = Path("A.hpp")
        self.header_b = Path("B.hpp")
        self.common_header = Path("common.hpp")

        self.unknown_file = Path("unknown.hpp")

        self.graph = {
            self.main_file: [self.header_a, self.header_b],
            self.other_file: [self.header_b],
            self.header_a: [self.common_header],
            self.header_b: [self.common_header],
            self.common_header: [],
        }

    def test_returns_direct_dependents(self):
        result = get_direct_dependents(
            self.graph,
            self.common_header,
        )

        self.assertCountEqual(
            result,
            [self.header_a, self.header_b],
        )

    def test_does_not_return_transitive_dependents(self):
        result = get_direct_dependents(
            self.graph,
            self.common_header,
        )

        self.assertNotIn(self.main_file, result)
        self.assertNotIn(self.other_file, result)

    def test_returns_multiple_dependents(self):
        result = get_direct_dependents(
            self.graph,
            self.header_b,
        )

        self.assertCountEqual(
            result,
            [self.main_file, self.other_file],
        )

    def test_returns_empty_list_when_no_file_depends_on_target(self):
        result = get_direct_dependents(
            self.graph,
            self.main_file,
        )

        self.assertEqual(result, [])

    def test_returns_empty_list_for_unknown_file(self):
        result = get_direct_dependents(
            self.graph,
            self.unknown_file,
        )

        self.assertEqual(result, [])

    def test_handles_circular_dependencies(self):
        circular_graph = {
            self.main_file: [self.header_a],
            self.header_a: [self.header_b],
            self.header_b: [self.main_file],
        }

        result = get_direct_dependents(
            circular_graph,
            self.main_file,
        )

        self.assertEqual(result, [self.header_b])

    def test_does_not_return_duplicate_dependents(self):
        duplicate_graph = {
            self.main_file: [
                self.header_a,
                self.header_a,
            ],
            self.header_a: [],
        }

        result = get_direct_dependents(
            duplicate_graph,
            self.header_a,
        )

        self.assertEqual(result, [self.main_file])



class TestGetTransitiveDependents(unittest.TestCase):
    def setUp(self):
        self.main_file = Path("main.cpp")
        self.other_file = Path("other.cpp")

        self.header_a = Path("A.hpp")
        self.header_b = Path("B.hpp")
        self.header_c = Path("C.hpp")
        self.common_header = Path("common.hpp")

        self.unknown_file = Path("unknown.hpp")

        self.graph = {
            self.main_file: [self.header_a, self.header_b],
            self.other_file: [self.header_b],
            self.header_a: [self.header_c],
            self.header_b: [self.common_header],
            self.header_c: [self.common_header],
            self.common_header: [],
        }

    def test_returns_direct_and_indirect_dependents(self):
        result = get_transitive_dependents(
            self.graph,
            self.common_header,
        )

        self.assertCountEqual(
            result,
            [
                self.header_b,
                self.header_c,
                self.main_file,
                self.other_file,
                self.header_a,
            ],
        )

    def test_does_not_return_only_direct_dependents(self):
        result = get_transitive_dependents(
            self.graph,
            self.common_header,
        )

        self.assertIn(self.header_b, result)
        self.assertIn(self.header_c, result)
        self.assertIn(self.main_file, result)
        self.assertIn(self.other_file, result)
        self.assertIn(self.header_a, result)

    def test_does_not_return_duplicate_dependents(self):
        result = get_transitive_dependents(
            self.graph,
            self.common_header,
        )

        self.assertEqual(
            len(result),
            len(set(result)),
        )

    def test_does_not_include_original_file(self):
        result = get_transitive_dependents(
            self.graph,
            self.main_file,
        )

        self.assertNotIn(self.main_file, result)

    def test_returns_empty_list_for_file_without_dependents(self):
        result = get_transitive_dependents(
            self.graph,
            self.main_file,
        )

        self.assertEqual(result, [])

    def test_returns_empty_list_for_unknown_file(self):
        result = get_transitive_dependents(
            self.graph,
            self.unknown_file,
        )

        self.assertEqual(result, [])

    def test_handles_circular_dependencies(self):
        circular_graph = {
            self.main_file: [self.header_a],
            self.header_a: [self.header_b],
            self.header_b: [self.main_file],
        }

        result = get_transitive_dependents(
            circular_graph,
            self.main_file,
        )

        self.assertCountEqual(
            result,
            [self.header_a, self.header_b],
        )

    def test_handles_multiple_paths_to_same_dependent(self):
        multiple_paths_graph = {
            self.main_file: [
                self.header_a,
                self.header_b,
            ],
            self.header_a: [self.common_header],
            self.header_b: [self.common_header],
            self.common_header: [],
        }

        result = get_transitive_dependents(
            multiple_paths_graph,
            self.common_header,
        )

        self.assertCountEqual(
            result,
            [
                self.header_a,
                self.header_b,
                self.main_file,
            ],
        )

    def test_handles_self_referencing_dependency(self):
        self_referencing_graph = {
            self.main_file: [self.main_file],
        }

        result = get_transitive_dependents(
            self_referencing_graph,
            self.main_file,
        )

        self.assertEqual(result, [])



if __name__ == "__main__":
    unittest.main()