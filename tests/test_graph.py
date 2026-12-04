import tempfile
import unittest
from pathlib import Path

from includegraph.graph import(
    build_dependency_graph,
    build_dependency_graph_with_report
)


class TestBuildDependencyGraph(unittest.TestCase):

    def test_builds_transitive_dependency_chain(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            main_file = project_dir / "main.cpp"
            header_a = project_dir / "A.hpp"
            header_b = project_dir / "B.hpp"
            header_c = project_dir / "C.hpp"

            main_file.write_text('#include "A.hpp"')
            header_a.write_text('#include "B.hpp"')
            header_b.write_text('#include "C.hpp"')
            header_c.write_text('// No includes')

            graph = build_dependency_graph(project_dir)

            self.assertIn(main_file, graph)
            self.assertIn(header_a, graph)
            self.assertIn(header_b, graph)
            self.assertIn(header_c, graph)

            self.assertEqual(graph[main_file], [header_a])
            self.assertEqual(graph[header_a], [header_b])
            self.assertEqual(graph[header_b], [header_c])
            self.assertEqual(graph[header_c], [])

    def test_discovers_all_supported_header_extensions(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            extensions = [".h", ".hpp", ".hh", ".hxx"]

            header_files = []

            for extension in extensions:
                header_file = project_dir / f"header{extension}"
                header_file.write_text("// No includes")
                header_files.append(header_file)

            graph = build_dependency_graph(project_dir)

            for header_file in header_files:
                with self.subTest(extension=header_file.suffix):
                    self.assertIn(header_file, graph)

    def test_discovers_all_supported_source_extensions(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            extensions = [".cpp", ".cc", ".cxx"]

            source_files = []

            for extension in extensions:
                source_file = project_dir / f"source{extension}"
                source_file.write_text("// No includes")
                source_files.append(source_file)

            graph = build_dependency_graph(project_dir)

            for source_file in source_files:
                with self.subTest(extension=source_file.suffix):
                    self.assertIn(source_file, graph)

    def test_includes_leaf_files_with_empty_dependency_lists(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            main_file = project_dir / "main.cpp"
            header_file = project_dir / "helper.hpp"

            main_file.write_text('#include "helper.hpp"')
            header_file.write_text("// No includes")

            graph = build_dependency_graph(project_dir)

            self.assertIn(header_file, graph)
            self.assertEqual(graph[header_file], [])

        
    def test_handles_shared_dependencies(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            main_file = project_dir / "main.cpp"
            header_a = project_dir / "A.hpp"
            header_b = project_dir / "B.hpp"
            common_header = project_dir / "common.hpp"

            main_file.write_text(
                '#include "A.hpp"\n#include "B.hpp"'
            )

            header_a.write_text('#include "common.hpp"')
            header_b.write_text('#include "common.hpp"')
            common_header.write_text('// Shared dependency')

            graph = build_dependency_graph(project_dir)

            self.assertEqual(
                graph[main_file],
                [header_a, header_b]
            )

            self.assertEqual(
                graph[header_a],
                [common_header]
            )

            self.assertEqual(
                graph[header_b],
                [common_header]
            )

            self.assertEqual(graph[common_header], [])

    def test_empty_project(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            graph, unresolved = build_dependency_graph_with_report(
                project_dir
            )

            self.assertEqual(graph, {})
            self.assertEqual(unresolved, {})




class TestBuildDependencyGraphWithReport(unittest.TestCase):

    def test_no_unresolved_includes(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            main_file = project_dir / "main.cpp"
            header_file = project_dir / "helper.hpp"

            main_file.write_text('#include "helper.hpp"')
            header_file.write_text("// No includes")

            graph, unresolved = build_dependency_graph_with_report(
                project_dir
            )

            self.assertEqual(graph[main_file], [header_file])
            self.assertEqual(unresolved, {})

    def test_single_unresolved_include(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            main_file = project_dir / "main.cpp"

            main_file.write_text('#include "missing.hpp"')

            graph, unresolved = build_dependency_graph_with_report(
                project_dir
            )

            self.assertEqual(graph[main_file], [])
            self.assertEqual(
                unresolved,
                {main_file: ["missing.hpp"]}
            )

    def test_multiple_unresolved_includes(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            main_file = project_dir / "main.cpp"

            main_file.write_text(
                '#include "missing.hpp"\n'
                '#include "unknown.hpp"'
            )

            graph, unresolved = build_dependency_graph_with_report(
                project_dir
            )

            self.assertEqual(graph[main_file], [])
            self.assertEqual(
                unresolved[main_file],
                ["missing.hpp", "unknown.hpp"]
            )

    def test_multiple_files_with_unresolved_includes(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            main_file = project_dir / "main.cpp"
            engine_file = project_dir / "engine.cpp"

            main_file.write_text('#include "missing.hpp"')
            engine_file.write_text('#include "graphics.hpp"')

            graph, unresolved = build_dependency_graph_with_report(
                project_dir
            )

            self.assertEqual(len(graph), 2)
            self.assertEqual(len(unresolved), 2)

            self.assertEqual(
                unresolved[main_file],
                ["missing.hpp"]
            )

            self.assertEqual(
                unresolved[engine_file],
                ["graphics.hpp"]
            )

    def test_mixed_resolved_and_unresolved_includes(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            main_file = project_dir / "main.cpp"
            header_file = project_dir / "helper.hpp"

            main_file.write_text(
                '#include "helper.hpp"\n'
                '#include "missing.hpp"'
            )

            header_file.write_text("// No includes")

            graph, unresolved = build_dependency_graph_with_report(
                project_dir
            )

            self.assertEqual(graph[main_file], [header_file])

            self.assertEqual(
                unresolved,
                {main_file: ["missing.hpp"]}
            )

    def test_empty_project(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            project_dir = Path(temp_dir)

            graph, unresolved = build_dependency_graph_with_report(
                project_dir
            )

            self.assertEqual(graph, {})
            self.assertEqual(unresolved, {})



if __name__ == "__main__":
    unittest.main()
