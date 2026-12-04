
import tempfile
import unittest
from pathlib import Path

from includegraph.discovery import discover_cpp_files, discover_include_dirs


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


    
class TestDiscoverIncludeDirs(unittest.TestCase):

    def test_discovers_nested_directories(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            src_dir = project_dir / "src"
            include_dir = project_dir / "include"
            nested_dir = include_dir / "utils"

            src_dir.mkdir()
            nested_dir.mkdir(parents=True)

            result = discover_include_dirs(project_dir)

            expected_dirs = {
                project_dir,
                src_dir,
                include_dir,
                nested_dir,
            }

            self.assertEqual(set(result), expected_dirs)

    def test_ignores_excluded_directories(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            src_dir = project_dir / "src"
            build_dir = project_dir / "build"
            vs_dir = project_dir / ".vs"
            git_dir = project_dir / ".git"

            src_dir.mkdir()
            build_dir.mkdir()
            vs_dir.mkdir()
            git_dir.mkdir()

            result = discover_include_dirs(project_dir)

            expected_dirs = {
                project_dir,
                src_dir,
            }
            
            self.assertEqual(set(result), expected_dirs)

    
    def test_raises_error_for_invalid_directory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            invalid_path = Path(temp_dir) / "nonexistent"

            with self.assertRaises(NotADirectoryError):
                discover_include_dirs(invalid_path)




if __name__ == "__main__":
    unittest.main()