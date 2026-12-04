
import tempfile
import unittest
from pathlib import Path

from includegraph.resolver import resolve_include


class TestResolveInclude(unittest.TestCase):
    def test_resolves_include_in_same_directory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            source_file = project_dir / "main.cpp"
            header_file = project_dir / "helper.hpp"

            source_file.touch()
            header_file.touch()

            result = resolve_include(
                source_file,
                "helper.hpp",
                [],
            )

            self.assertEqual(result, header_file)

    
    def test_resolves_include_from_include_directory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            src_dir = project_dir / "src"
            include_dir = project_dir / "include"

            src_dir.mkdir()
            include_dir.mkdir()

            source_file = src_dir / "main.cpp"
            header_file = include_dir / "logger.hpp"

            source_file.touch()
            header_file.touch()

            result = resolve_include(
                source_file,
                "logger.hpp",
                [project_dir, src_dir, include_dir],
            )

            self.assertEqual(result, header_file)

    
    def test_returns_none_when_include_not_found(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            source_file = project_dir / "main.cpp"
            source_file.touch()

            result = resolve_include(
                source_file,
                "missing.hpp",
                [],
            )

            self.assertIsNone(result)



if __name__ == "__main__":
    unittest.main()
