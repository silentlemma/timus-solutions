"""Regression tests for structural errors and multilingual README equivalence."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
import readme_lint as lint  # noqa: E402 - standalone discovery needs the repository import path

HEADINGS = {
    "en": [
        "Task",
        "Input",
        "Output",
        "Checking",
        "Examples",
        "Solution",
        "Language notes",
        "Solutions",
    ],
    "ru": [
        "Задача",
        "Входные данные",
        "Выходные данные",
        "Проверка",
        "Примеры",
        "Решение",
        "Особенности языков",
        "Решения",
    ],
    "zh": ["任务", "输入", "输出", "检查", "样例", "解法", "语言说明", "解答"],
    "es": [
        "Tarea",
        "Entrada",
        "Salida",
        "Evaluación",
        "Ejemplos",
        "Solución",
        "Notas por lenguaje",
        "Soluciones",
    ],
}
ROW = "| [1000_math.cpp](1000_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 96 KB | 123456 |"
TABLE = (
    "| File | Language | Approach | Complexity | Verdict | Time | Memory | Submission |\n|---|---|---|---|---|---|---|---|\n"
    + ROW
)


class ReadmeTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.folder = self.root / "1000-1099/1000"
        (self.folder / "tests").mkdir(parents=True)
        (self.folder / "1000_math.cpp").write_text("int main() {}\n", encoding="utf-8")
        (self.folder / "tests/01.in").write_bytes(b"1 2\n")
        (self.folder / "tests/01.out").write_bytes(b"3\n")
        (self.folder / "tests/tests.json").write_text(
            json.dumps({"cases": [{"name": "01", "example": True}]}), encoding="utf-8"
        )
        for language, name in lint.DOCS.items():
            body = [
                "# 1000. Add two numbers",
                "",
                f"[Timus 1000](https://acm.timus.ru/problem.aspx?space=1&num=1000) · {lint.DIFFICULTY[language]} 1 · math",
                "",
                "Original problem by Example Author.",
                "",
                lint.language_switch(language),
                "",
            ]
            for title in HEADINGS[language]:
                body += ["## " + title, ""]
                if title == HEADINGS[language][4]:
                    body += ["### Example 1", "", "```", "1 2", "```", "", "```", "3", "```", ""]
                elif title == HEADINGS[language][-1]:
                    body += [TABLE, ""]
                else:
                    body += ["A nonempty explanation.", ""]
            (self.folder / name).write_text("\n".join(body), encoding="utf-8")

    def mutate(self, old, new, name="README.md"):
        path = self.folder / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def codes(self):
        return {issue.code for issue in lint.check_problem(self.folder, self.root)}

    def test_valid_translations_and_single_base_source(self):
        self.assertEqual(self.codes(), set())

    def test_missing_translation(self):
        (self.folder / "README.ru.md").unlink()
        self.assertIn("readme_missing", self.codes())

    def test_header_validates_number_origin_and_language_links(self):
        self.mutate("# 1000.", "# 1001.")
        self.mutate("Original problem by Example Author.", "")
        self.mutate("(README.ru.md)", "(README.zh.md)")
        self.assertTrue({"title", "origin", "language_switch"} <= self.codes())

    def test_localized_metadata_and_cross_language_facts(self):
        self.mutate("сложность 1", "difficulty 1", "README.ru.md")
        self.mutate("难度 1", "难度 2", "README.zh.md")
        self.assertTrue({"metadata", "translation_metadata"} <= self.codes())

    def test_missing_duplicate_empty_and_reordered_sections(self):
        self.mutate("## Input", "## Task")
        self.mutate("## Output\n\nA nonempty explanation.", "## Output")
        self.mutate("## Checking", "## Language notes")
        self.assertTrue({"section_count", "empty_section", "section_order"} <= self.codes())

    def test_fenced_and_commented_headings_are_not_sections(self):
        self.mutate(
            "## Solution\n\n",
            "## Solution\n\n<!--\n## Task\n-->\n\n~~~~text\n## Input\n```\n~~~~\n\n",
        )
        self.assertEqual(self.codes(), set())

    def test_unclosed_fence_and_skipped_heading_levels(self):
        self.mutate("### Example 1", "#### Example 1")
        self.mutate("## Solutions", "~~~text\n## Solutions")
        self.assertTrue({"heading_level", "fence", "section_count"} <= self.codes())

    def test_translation_subsection_shape_and_examples(self):
        self.mutate(
            "### Example 1", "### Example 1\n\n#### More detail\n\nExplanation.", "README.ru.md"
        )
        self.mutate("\n3\n```", "\n4\n```", "README.zh.md")
        self.assertTrue({"translation_structure", "translation_examples"} <= self.codes())

    def test_examples_are_bound_to_actual_test_files(self):
        (self.folder / "tests/01.out").write_bytes(b"4\n")
        self.assertIn("example_tests", self.codes())

    def test_missing_example_and_path_traversal_are_reported(self):
        (self.folder / "tests/01.in").unlink()
        self.assertIn("example_manifest", self.codes())
        (self.folder / "tests/tests.json").write_text(
            '{"cases":[{"name":"../secret","example":true}]}', encoding="utf-8"
        )
        self.assertIn("example_manifest", self.codes())

    def test_crlf_is_equivalent_without_rewriting(self):
        path = self.folder / "README.ru.md"
        data = path.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
        path.write_bytes(data)
        self.assertEqual(self.codes(), set())
        self.assertEqual(path.read_bytes(), data)

    def test_solution_metrics_and_duplicates(self):
        self.mutate("| 96 KB | 123456 |", "| 96 | 123456 |", "README.es.md")
        self.mutate(ROW, ROW + "\n" + ROW)
        self.assertTrue({"metrics", "duplicate_solution", "translation_table"} <= self.codes())

    def test_table_requires_header_and_eight_columns(self):
        self.mutate("|---|---|---|---|---|---|---|---|\n", "")
        self.mutate("| 96 KB | 123456 |", "| 96 KB |")
        self.assertTrue({"table_header", "table_columns"} <= self.codes())

    def test_table_link_and_unlisted_source(self):
        self.mutate("](1000_math.cpp)", "](../1000_math.cpp)")
        (self.folder / "1000_math.go").write_text("package main\n", encoding="utf-8")
        self.assertTrue({"solution_link", "source_coverage"} <= self.codes())

    def test_optimized_sources_require_description_and_grouped_tables(self):
        (self.folder / "1000_math_optimized.cpp").write_text("int main() {}\n", encoding="utf-8")
        self.assertTrue(
            {"optimized_description", "solution_groups", "source_coverage"} <= self.codes()
        )

    def test_valid_distinct_optimized_sources_and_translated_groups(self):
        (self.folder / "1000_math_optimized.cpp").write_text("int main() {}\n", encoding="utf-8")
        for language, name in lint.DOCS.items():
            headings = lint.TITLES[language]
            explanation = "## " + headings["optimized"][0] + "\n\nBounded buffers.\n\n"
            self.mutate(
                "## " + HEADINGS[language][-2], explanation + "## " + HEADINGS[language][-2], name
            )
            grouped = "### " + headings["simple"][0] + "\n\n" + TABLE
            grouped += (
                "\n\n### "
                + headings["fast"][0]
                + "\n\n"
                + TABLE.replace("1000_math.cpp", "1000_math_optimized.cpp")
            )
            self.mutate(TABLE, grouped, name)
        self.assertEqual(self.codes(), set())
        self.mutate("### Optimized", "### Simple")
        self.assertIn("solution_groups", self.codes())

    def test_invalid_manifest_shape_is_a_finding(self):
        for manifest in [{"cases": [None]}, {"cases": None}, []]:
            (self.folder / "tests/tests.json").write_text(json.dumps(manifest), encoding="utf-8")
            self.assertIn("example_manifest", self.codes())

    def test_generator_is_not_a_solution(self):
        (self.folder / "1000_math_table.py").write_text("print(1)\n", encoding="utf-8")
        self.assertEqual(self.codes(), set())

    def test_explicit_scope_and_invalid_selection(self):
        (self.root / "1100-1199/1100").mkdir(parents=True)
        self.assertEqual(lint.select_folders(self.root, ["1000", "1000"]), [self.folder])
        for number in ["../1000", "100", "9999"]:
            with self.assertRaises(ValueError):
                lint.select_folders(self.root, [number])

    @unittest.skipUnless(shutil.which("make"), "GNU Make is unavailable")
    def test_make_selection_root_and_lint_integration(self):
        args = ["make", "--no-print-directory", "-C", str(REPO)]
        checked = subprocess.run(
            args + ["lint-readme", "1000", f"QUALITY_ROOT={self.root}", f"PYTHON={sys.executable}"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)
        dry = subprocess.run(args + ["-n", "lint", "1000"], capture_output=True, text=True)
        self.assertEqual(dry.returncode, 0, dry.stderr)
        self.assertIn("readme_lint.py 1000", dry.stdout)
        self.assertIn("code_quality.py lint 1000", dry.stdout)
        code = subprocess.run(args + ["-n", "lint-code", "1000"], capture_output=True, text=True)
        self.assertEqual(code.returncode, 0, code.stderr)
        self.assertIn("code_quality.py lint 1000", code.stdout)
        self.assertNotIn("readme_lint.py", code.stdout)
        self.mutate("## Input", "## Missing")
        failed = subprocess.run(
            args + ["lint", "1000", f"QUALITY_ROOT={self.root}", f"PYTHON={sys.executable}"],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(failed.returncode, 0)
        self.assertNotIn("code_quality.py lint", failed.stdout)


if __name__ == "__main__":
    unittest.main()
