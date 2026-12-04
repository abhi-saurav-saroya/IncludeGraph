import tempfile
import unittest
from pathlib import Path

from includegraph.helper import format_path


class TestFormatPath(unittest.TestCase):

    def test_converts_absolute_path_to_relative_path(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_root = Path(temp_dir)

            file_path = project_root / "src" / "main.cpp"

            result = format_path(file_path, project_root)

            self.assertEqual(result, str(Path("src") / "main.cpp"))

    def test_handles_nested_directory_path(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_root = Path(temp_dir)

            file_path = (
                project_root / "include" / "core" / "utils" / "helper.hpp"
            )

            result = format_path(file_path, project_root)

            self.assertEqual(
                result,
                str(Path("include") / "core" / "utils" / "helper.hpp")
            )

    def test_returns_original_path_when_outside_project_root(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_root = Path(temp_dir)

            outside_path = Path(temp_dir).parent / "external.hpp"

            result = format_path(outside_path, project_root)

            self.assertEqual(result, str(outside_path))

    def test_handles_project_root_itself(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_root = Path(temp_dir)

            result = format_path(project_root, project_root)

            self.assertEqual(result, ".")

    def test_returns_string(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_root = Path(temp_dir)

            file_path = project_root / "main.cpp"

            result = format_path(file_path, project_root)

            self.assertIsInstance(result, str)

    def test_does_not_match_similar_directory_prefix(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_root = Path(temp_dir) / "project"
            outside_path = Path(temp_dir) / "project_backup" / "main.cpp"

            result = format_path(outside_path, project_root)

            self.assertEqual(result, str(outside_path))


if __name__ == "__main__":
    unittest.main()