
import tempfile
import unittest
from pathlib import Path

from includegraph.discovery import discover_cpp_files


class TestDiscoverCppFiles(unittest.TestCase):
    def test_discovers_supported_source_extensions(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            expected_files = [
                "main.c",
                "engine.cc",
                "game.cpp",
                "module.cxx",
                "header.h",
                "engine.hh",
                "game.hpp",
                "module.hxx",
            ]

            for filename in expected_files:
                (project_dir / filename).touch()

            (project_dir / "README.md").touch()
            (project_dir / "image.png").touch()

            result = discover_cpp_files(project_dir)

            discovered_names = {
                path.name for path in result
            }

            self.assertEqual(
                discovered_names,
                set(expected_files),
            )

    
    def test_ignores_excluded_directories(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            (project_dir / "main.cpp").touch()

            build_dir = project_dir / "build"
            build_dir.mkdir()
            (build_dir / "generated.cpp").touch()

            git_dir = project_dir / ".git"
            git_dir.mkdir()
            (git_dir / "internal.cpp").touch()

            result = discover_cpp_files(project_dir)

            discovered_names = {
                path.name for path in result
            }

            self.assertEqual(discovered_names, {"main.cpp"})



if __name__ == "__main__":
    unittest.main()