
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


    def test_prefers_first_matching_include_directory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            src_dir = project_dir / "src"
            include_dir = project_dir / "include"
            vendor_dir = project_dir / "vendor"

            src_dir.mkdir()
            include_dir.mkdir()
            vendor_dir.mkdir()

            src_file = src_dir / "main.cpp"
            src_file.touch()

            logger_in_include = include_dir / "logger.hpp"
            logger_in_include.touch()

            logger_in_vendor = vendor_dir / "logger.hpp"
            logger_in_vendor.touch()

            result = resolve_include(
                src_file,
                "logger.hpp",
                [include_dir, vendor_dir]
            )

            self.assertEqual(result, logger_in_include)

    def test_prefers_same_directory_over_include_directory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            src_dir = project_dir / "src"
            include_dir = project_dir / "include"

            src_dir.mkdir()
            include_dir.mkdir()

            src_file = src_dir / "main.cpp"
            logger_in_src = src_dir / "logger.hpp"
            logger_in_include = include_dir / "logger.hpp"

            src_file.touch()
            logger_in_src.touch()
            logger_in_include.touch()

            result = resolve_include(
                src_file,
                "logger.hpp",
                [include_dir, src_dir]
            )

            self.assertEqual(result, logger_in_src)

    def test_resolves_nested_include_path(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            src_dir = project_dir / "src"
            include_dir = project_dir / "include"
            utils_dir = include_dir / "utils"

            src_dir.mkdir()
            utils_dir.mkdir(parents=True)

            source_file = src_dir / "main.cpp"
            header_file = utils_dir / "logger.hpp"

            source_file.touch()
            header_file.touch()

            result = resolve_include(
                source_file,
                "utils/logger.hpp",
                [include_dir]
            )

            self.assertEqual(result, header_file)

    
    def test_resolves_absolute_include_path(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            src_dir = project_dir / "src"
            src_dir.mkdir()

            source_file = src_dir / "main.cpp"
            header_file = project_dir / "logger.hpp"

            source_file.touch()
            header_file.touch()

            result = resolve_include(
                source_file,
                str(header_file),
                []
            )

            self.assertEqual(result, header_file)


    def test_returns_none_when_include_target_is_directory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            src_dir = project_dir / "src"
            include_dir = project_dir / "include"

            src_dir.mkdir()
            include_dir.mkdir()

            source_file = src_dir / "main.cpp"
            source_file.touch()

            utils_dir = include_dir / "utils"
            utils_dir.mkdir()

            result = resolve_include(
                source_file,
                "utils",
                [include_dir]
            )

            self.assertIsNone(result)




if __name__ == "__main__":
    unittest.main()
