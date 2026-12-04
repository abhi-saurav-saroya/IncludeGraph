import unittest
from pathlib import Path

from includegraph.reporting import get_unresolved_includes


class TestGetUnresolvedIncludes(unittest.TestCase):
    def test_no_unresolved_includes(self):
        unresolved = {}

        result = get_unresolved_includes(unresolved)

        self.assertEqual(result, {})

    def test_single_unresolved_include(self):
        unresolved = {
            Path("main.cpp"): ["missing.hpp"]
        }

        result = get_unresolved_includes(unresolved)

        self.assertEqual(
            result,
            {
                Path("main.cpp"): ["missing.hpp"]
            }
        )

    def test_multiple_unresolved_includes(self):
        unresolved = {
            Path("main.cpp"): ["missing.hpp", "unknown.hpp"]
        }

        result = get_unresolved_includes(unresolved)

        self.assertEqual(
            result[Path("main.cpp")],
            ["missing.hpp", "unknown.hpp"]
        )

    def test_multiple_files_with_unresolved_includes(self):
        unresolved = {
            Path("main.cpp"): ["missing.hpp"],
            Path("engine.cpp"): ["graphics.hpp"],
        }

        result = get_unresolved_includes(unresolved)

        self.assertEqual(len(result), 2)
        self.assertIn(Path("main.cpp"), result)
        self.assertIn(Path("engine.cpp"), result)

    def test_ignores_files_without_unresolved_includes(self):
        unresolved = {
            Path("main.cpp"): [],
            Path("engine.cpp"): ["missing.hpp"],
        }

        result = get_unresolved_includes(unresolved)

        self.assertNotIn(Path("main.cpp"), result)
        self.assertIn(Path("engine.cpp"), result)


if __name__ == "__main__":
    unittest.main()