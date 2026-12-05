import unittest
from pathlib import Path

from includegraph.cycles import find_cycles


class TestFindCycles(unittest.TestCase):
    def test_no_cycles(self):
        graph = {
            Path("A.hpp"): [Path("B.hpp")],
            Path("B.hpp"): [Path("C.hpp")],
            Path("C.hpp"): [],
        }

        self.assertEqual(find_cycles(graph), [])

    def test_simple_two_file_cycle(self):
        graph = {
            Path("A.hpp"): [Path("B.hpp")],
            Path("B.hpp"): [Path("A.hpp")],
        }

        cycles = find_cycles(graph)

        self.assertEqual(len(cycles), 1)
        self.assertEqual(
            set(cycles[0]),
            {Path("A.hpp"), Path("B.hpp")}
        )
        self.assertEqual(cycles[0][0], cycles[0][-1])

    def test_three_file_cycle(self):
        graph = {
            Path("A.hpp"): [Path("B.hpp")],
            Path("B.hpp"): [Path("C.hpp")],
            Path("C.hpp"): [Path("A.hpp")],
        }

        cycles = find_cycles(graph)

        self.assertEqual(len(cycles), 1)
        self.assertEqual(
            set(cycles[0]),
            {
                Path("A.hpp"),
                Path("B.hpp"),
                Path("C.hpp"),
            }
        )
        self.assertEqual(cycles[0][0], cycles[0][-1])

    def test_multiple_independent_cycles(self):
        graph = {
            Path("A.hpp"): [Path("B.hpp")],
            Path("B.hpp"): [Path("A.hpp")],
            Path("C.hpp"): [Path("D.hpp")],
            Path("D.hpp"): [Path("C.hpp")],
        }

        cycles = find_cycles(graph)

        self.assertEqual(len(cycles), 2)

    def test_self_referencing_file(self):
        graph = {
            Path("A.hpp"): [Path("A.hpp")],
        }

        cycles = find_cycles(graph)

        self.assertEqual(
            cycles,
            [[Path("A.hpp"), Path("A.hpp")]]
        )

    def test_mixed_cyclic_and_non_cyclic_dependencies(self):
        graph = {
            Path("A.hpp"): [Path("B.hpp")],
            Path("B.hpp"): [Path("C.hpp")],
            Path("C.hpp"): [Path("A.hpp")],
            Path("D.hpp"): [Path("E.hpp")],
            Path("E.hpp"): [],
        }

        cycles = find_cycles(graph)

        self.assertEqual(len(cycles), 1)
        self.assertEqual(
            set(cycles[0]),
            {
                Path("A.hpp"),
                Path("B.hpp"),
                Path("C.hpp"),
            }
        )

    def test_empty_graph(self):
        self.assertEqual(find_cycles({}), [])


if __name__ == "__main__":
    unittest.main()