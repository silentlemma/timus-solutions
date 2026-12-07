#!/usr/bin/env python3
"""Check the shared structure and factual fields of translated problem write-ups."""

import argparse
from collections import Counter
from dataclasses import dataclass
import html
import json
from pathlib import Path
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent
DOCS = {"en": "README.md", "ru": "README.ru.md", "zh": "README.zh.md", "es": "README.es.md"}
NAMES = {"en": "English", "ru": "Русский", "zh": "中文", "es": "Español"}
DIFFICULTY = {"en": "difficulty", "ru": "сложность", "zh": "难度", "es": "dificultad"}
ORDER = (
    "task",
    "input",
    "output",
    "checking",
    "examples",
    "solution",
    "optimized",
    "notes",
    "solutions",
)
TITLES = {
    "en": {
        "task": ("Task",),
        "input": ("Input",),
        "output": ("Output",),
        "checking": ("Checking",),
        "examples": ("Examples",),
        "solution": ("Solution",),
        "optimized": ("Optimized solutions",),
        "notes": ("Language notes",),
        "solutions": ("Solutions",),
        "simple": ("Simple",),
        "fast": ("Optimized",),
    },
    "ru": {
        "task": ("Задача",),
        "input": ("Входные данные",),
        "output": ("Выходные данные",),
        "checking": ("Проверка",),
        "examples": ("Примеры",),
        "solution": ("Решение",),
        "optimized": ("Оптимизированные решения",),
        "notes": ("Особенности языков",),
        "solutions": ("Решения",),
        "simple": ("Простые",),
        "fast": ("Оптимизированные",),
    },
    "zh": {
        "task": ("任务",),
        "input": ("输入",),
        "output": ("输出",),
        "checking": ("评测方式", "检查"),
        "examples": ("样例",),
        "solution": ("题解", "解法"),
        "optimized": ("优化解法",),
        "notes": ("各语言说明", "语言说明"),
        "solutions": ("题解代码", "解答"),
        "simple": ("简单版本",),
        "fast": ("优化版本",),
    },
    "es": {
        "task": ("Tarea",),
        "input": ("Entrada",),
        "output": ("Salida",),
        "checking": ("Evaluación", "Comprobación"),
        "examples": ("Ejemplos",),
        "solution": ("Solución",),
        "optimized": ("Soluciones optimizadas",),
        "notes": ("Notas por lenguaje", "Notas de lenguaje"),
        "solutions": ("Soluciones",),
        "simple": ("Sencillas",),
        "fast": ("Optimizadas",),
    },
}
SOURCE = re.compile(r"[0-9]{4}_[a-z_]+\.(?:cpp|go|java|py|rs)\Z")
HEADING = re.compile(r"^(#{1,6})[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
FILE_CELL = re.compile(r"\[([^]]+)\]\(([^)]+)\)(?:\s*\\?\*)?\Z")
SOURCE_REFERENCE = re.compile(
    r"(?<![A-Za-z0-9_])([0-9]{4}_[a-z][a-z0-9_]*\.(?:cpp|go|java|py|rs))"
    r"(?![A-Za-z0-9_])"
)
RECEIPT_MARKER = re.compile(r"[#№]\s*([1-9][0-9]{4,})(?![0-9])")
RECEIPT_CONTEXT = re.compile(
    r"(?<!\w)(?:Accepted(?:\s+(?:submission|receipt))?|submissions?|receipts?|AC|"
    r"посыл[а-яё]*|env[ií]os?|aceptad[oa]s?)(?:\s|[`*_:–—-])*"
    r"(?:(?:No\.?|n[º°]\.?|[#№])\s*)?([1-9][0-9]{4,})(?![0-9])"
    r"|(?:提交(?:记录|编号|号)?|已接受(?:的?提交)?)(?:\s|[`*_:：–—-])*"
    r"(?:[#№]\s*)?([1-9][0-9]{4,})(?![0-9])",
    re.IGNORECASE,
)
RECEIPT_URL = re.compile(
    r"getsubmit\.aspx(?:/([1-9][0-9]*)(?:\.[a-z0-9]+)?"
    r"|\?[^\s<>`)\]]*?\b(?:id|submit)=([1-9][0-9]*))",
    re.IGNORECASE,
)


@dataclass
class Issue:
    file: str
    line: int
    code: str
    message: str


def language_switch(language):
    return " · ".join(
        "**" + NAMES[key] + "**" if key == language else f"[{NAMES[key]}]({name})"
        for key, name in DOCS.items()
    )


def markdown(text):
    """Return headings, fenced blocks and ordinary lines, ignoring fenced headings."""
    headings, blocks, ordinary = [], [], []
    active = None
    commented = False
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw
        if active is not None:
            if re.fullmatch(
                r" {0,3}" + re.escape(active[0][0]) + "{" + str(len(active[0])) + r",}\s*", line
            ):
                blocks.append((active[1], active[2], "\n".join(active[3])))
                active = None
            else:
                active[3].append(line)
            continue
        # HTML comments do not introduce structural headings or tables.
        visible = []
        while line:
            if commented:
                _, found, line = line.partition("-->")
                if not found:
                    line = ""
                else:
                    commented = False
            else:
                before, found, after = line.partition("<!--")
                visible.append(before)
                line = after
                if found:
                    commented = True
        line = "".join(visible)
        fence = FENCE.match(line)
        if fence:
            active = [fence[1], number, fence[2].strip(), []]
            continue
        ordinary.append((number, line))
        heading = HEADING.match(line)
        if heading:
            headings.append((number, len(heading[1]), heading[2].strip()))
    return headings, blocks, ordinary, active[1] if active else None


def cells(line):
    if not line.strip().startswith("|") or not line.rstrip().endswith("|"):
        return []
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip()[1:-1])]


def reference_placement(ordinary, blocks, sections, table_lines):
    """Find recognizable solution/receipt references outside solution-table rows."""
    content = [(line, value) for line, value in ordinary if line not in table_lines]
    for line, tag, body in blocks:
        parent = next((key for start, key, _ in reversed(sections) if start < line), None)
        # Only actual example I/O is exempt, not arbitrary fenced prose or pseudocode.
        if parent == "examples" and not tag:
            continue
        content.extend((line + offset, value) for offset, value in enumerate(body.splitlines(), 1))
    findings = []
    for line, value in sorted(content):
        value = re.sub(r"\\([_.*#])", r"\1", html.unescape(unquote(value)))
        files = set()
        for match in SOURCE_REFERENCE.finditer(value):
            name = match[1]
            test_path = re.search(
                r"(?:^|[/\s(`])tests/(?:[A-Za-z0-9_-]+/)*$", value[: match.start()]
            )
            if not name.endswith("_table.py") and not test_path:
                files.add(name)
        files = sorted(files)
        if files:
            findings.append(
                (
                    line,
                    "solution_reference_outside_table",
                    "Solution filenames belong only in solution tables: " + ", ".join(files),
                )
            )
        receipts = set(RECEIPT_MARKER.findall(value))
        for expression in (RECEIPT_CONTEXT, RECEIPT_URL):
            for match in expression.finditer(value):
                receipts.update(group for group in match.groups() if group)
        if receipts:
            findings.append(
                (
                    line,
                    "receipt_reference_outside_table",
                    "Submission references belong only in solution tables: "
                    + ", ".join(sorted(receipts, key=int)),
                )
            )
    return findings


def select_folders(root, problems):
    if problems:
        result = []
        for number in sorted(set(problems)):
            if not re.fullmatch(r"[0-9]{4}", number):
                raise ValueError("Invalid problem number: " + number)
            first = int(number) // 100 * 100
            folder = root / f"{first}-{first + 99}" / number
            if not folder.is_dir():
                raise ValueError("Missing problem folder: " + str(folder))
            result.append(folder)
        return result
    return sorted(
        path
        for path in root.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9][0-9][0-9]/[0-9][0-9][0-9][0-9]")
        if path.is_dir()
    )


def check_problem(folder, root):
    issues, documents = [], {}
    number = folder.name
    sources = {
        p.name
        for p in folder.iterdir()
        if p.is_file() and SOURCE.fullmatch(p.name) and not p.name.endswith("_table.py")
    }

    def add(path, line, code, message):
        issues.append(Issue(path.relative_to(root).as_posix(), line, code, message))

    for source in sorted(sources):
        if not source.startswith(number + "_"):
            add(
                folder / source,
                1,
                "source_number",
                "Source filename must start with the problem number",
            )

    for language, name in DOCS.items():
        path = folder / name
        try:
            text = path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as error:
            add(path, 1, "readme_missing", f"Cannot read required write-up: {error}")
            continue
        lines = text.splitlines()
        header = lines[:7] + [""] * max(0, 7 - len(lines))
        if not re.fullmatch(r"# " + number + r"\. \S.*", header[0]):
            add(path, 1, "title", f"Expected '# {number}. <nonempty title>'")
        if any(header[index].strip() for index in (1, 3, 5)):
            add(path, 2, "header_spacing", "Separate the four header lines with blank lines")
        link = f"[Timus {number}](https://acm.timus.ru/problem.aspx?space=1&num={number})"
        meta = re.fullmatch(
            re.escape(link) + " · " + DIFFICULTY[language] + r" ([0-9]+) · ([a-z_]+(?:, [a-z_]+)*)",
            header[2],
        )
        if not meta:
            add(
                path,
                3,
                "metadata",
                "Expected the exact problem link, localized difficulty and approach tags",
            )
        if not header[4].strip() or re.match(r"[#|*`\[]|<!--", header[4]):
            add(
                path,
                5,
                "origin",
                "Expected one prose line crediting the original author or contest",
            )
        if header[6] != language_switch(language):
            add(
                path,
                7,
                "language_switch",
                "Expected links to the other three write-ups and the bold current language",
            )
        headings, blocks, ordinary, unclosed = markdown(text)
        if unclosed:
            add(path, unclosed, "fence", "Unclosed fenced code block")
        titles = {title: key for key, values in TITLES[language].items() for title in values}
        sections = [
            (line, titles.get(title, "extra"), title)
            for line, level, title in headings
            if level == 2
        ]
        counts = Counter(key for _, key, _ in sections)
        for key in ORDER:
            if key != "optimized" and counts[key] != 1:
                add(
                    path,
                    1,
                    "section_count",
                    f"Expected exactly one '{TITLES[language][key][0]}' section; found {counts[key]}",
                )
        if counts["optimized"] > 1:
            add(path, 1, "section_count", "Repeated optimized-solutions section")
        known = [key for _, key, _ in sections if key in ORDER]
        expected = [key for key in ORDER if key in known]
        if known != expected:
            previous = -1
            for line, key, _ in sections:
                if key not in ORDER:
                    continue
                position = ORDER.index(key)
                if position < previous:
                    add(
                        path,
                        line,
                        "section_order",
                        "Required section order: " + " -> ".join(expected),
                    )
                    break
                previous = position
        if sum(level == 1 for _, level, _ in headings) != 1:
            add(path, 1, "title_count", "Expected exactly one top-level title")
        for index, (line, key, title) in enumerate(sections):
            end = sections[index + 1][0] if index + 1 < len(sections) else len(lines) + 1
            body = [
                value
                for at, value in ordinary
                if line < at < end and value.strip() and not HEADING.match(value)
            ]
            if not body and not any(line < at < end for at, _, _ in blocks):
                add(path, line, "empty_section", f"Section '{title}' is empty")
        previous = 0
        for line, level, _ in headings:
            if level > previous + 1:
                add(path, line, "heading_level", "Heading levels must not skip a level")
            previous = level
        structure, roles = [], {}
        major, group = None, None
        for line, level, title in headings:
            key = titles.get(title, "extra")
            if level == 2:
                major, group = key, None
            elif level == 3 and major == "solutions":
                group = key
                if key in ("simple", "fast"):
                    roles[line] = key
            structure.append(
                (
                    level,
                    key if level == 2 or (level == 3 and major == "solutions") else "subsection",
                )
            )
        rows, row_groups, table_lines = {}, {}, set()
        major, group = None, None
        previous_cells, table_columns = [], 0
        heading_at = {line: (level, title) for line, level, title in headings}
        for line, value in ordinary:
            if line in heading_at:
                level, title = heading_at[line]
                if level == 2:
                    major, group = titles.get(title, "extra"), None
                elif level == 3 and major == "solutions":
                    group = titles.get(title, "extra")
            parts = cells(value)
            if not parts:
                previous_cells, table_columns = [], 0
            elif all(re.fullmatch(r":?-{3,}:?", cell) for cell in parts):
                table_columns = len(parts) if len(previous_cells) == len(parts) else 0
            match = FILE_CELL.fullmatch(parts[0]) if parts else None
            previous_cells = parts
            if not match or not SOURCE.fullmatch(match[1]):
                continue
            filename, target = match.group(1, 2)
            if major == "solutions" and table_columns == 8 and len(parts) == 8:
                table_lines.add(line)
            if major != "solutions":
                add(path, line, "table_location", "Solution rows belong in the Solutions section")
            if len(parts) != 8 or any(not part for part in parts):
                add(
                    path,
                    line,
                    "table_columns",
                    "Solution rows need eight nonempty cells, including submission ID",
                )
            if table_columns != 8:
                add(
                    path,
                    line,
                    "table_header",
                    "A solution table needs an eight-column header and Markdown separator",
                )
            if filename in rows:
                add(path, line, "duplicate_solution", "Repeated solution row: " + filename)
            if target != filename or filename not in sources:
                add(
                    path,
                    line,
                    "solution_link",
                    "Solution must link to an existing local source with the same name",
                )
            if len(parts) == 8:
                if (
                    not re.fullmatch(r"[0-9]+(?:\.[0-9]+)? s", parts[5])
                    or not re.fullmatch(r"[0-9]+ KB", parts[6])
                    or not re.fullmatch(r"[0-9]+", parts[7])
                ):
                    add(
                        path,
                        line,
                        "metrics",
                        "Expected time in seconds, memory in KB and a numeric submission ID",
                    )
            rows[filename] = tuple(parts)
            row_groups[filename] = group
        for line, code, message in reference_placement(ordinary, blocks, sections, table_lines):
            add(path, line, code, message)
        if not rows:
            add(path, 1, "solution_table", "No solution rows found")
        if set(rows) != sources:
            add(
                path,
                1,
                "source_coverage",
                "Solution rows and source files differ: " + ", ".join(sorted(set(rows) ^ sources)),
            )
        grouped = bool(roles) or any("_optimized." in name for name in sources)
        if grouped:
            if counts["optimized"] != 1:
                add(
                    path,
                    1,
                    "optimized_description",
                    "Distinct optimized sources require an Optimized solutions explanation",
                )
            if list(roles.values()) != ["simple", "fast"]:
                add(
                    path,
                    1,
                    "solution_groups",
                    "Solutions must contain Simple then Optimized subsections, each once",
                )
            if not all(key in row_groups.values() for key in ("simple", "fast")):
                add(
                    path,
                    1,
                    "solution_groups",
                    "Both Simple and Optimized tables need solution rows",
                )
            for filename, key in row_groups.items():
                if key not in ("simple", "fast") or ("_optimized." in filename and key != "fast"):
                    add(path, 1, "solution_group", "Incorrect table group for " + filename)
        elif counts["optimized"]:
            add(
                path,
                1,
                "solution_groups",
                "An Optimized solutions section requires the two solution groups",
            )
        documents[language] = {
            "path": path,
            "structure": structure,
            "rows": rows,
            "groups": row_groups,
            "row_order": list(rows),
            "metadata": meta.groups() if meta else None,
            "examples": [content for _, tag, content in blocks if not tag],
        }
        for line, tag, _ in blocks:
            parent = next((key for start, key, _ in reversed(sections) if start < line), None)
            if not tag and parent != "examples":
                add(
                    path,
                    line,
                    "example_location",
                    "Untagged code blocks are reserved for the Examples section",
                )
    reference = documents.get("en")
    if reference:
        for language, document in documents.items():
            if language == "en":
                continue
            for key, code in (
                ("structure", "translation_structure"),
                ("metadata", "translation_metadata"),
                ("rows", "translation_table"),
                ("groups", "translation_groups"),
                ("row_order", "translation_row_order"),
                ("examples", "translation_examples"),
            ):
                if key == "metadata" and (document[key] is None or reference[key] is None):
                    continue
                if document[key] != reference[key]:
                    add(document["path"], 1, code, key.capitalize() + " differ from README.md")
        manifest_path = folder / "tests/tests.json"
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
            if not isinstance(manifest, dict) or not isinstance(manifest.get("cases"), list):
                raise ValueError("tests.json must contain a cases array")
            wanted = []
            for case in manifest["cases"]:
                if not isinstance(case, dict):
                    raise ValueError("Each test case must be an object")
                if case.get("example"):
                    name = case["name"]
                    if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_-]+", name):
                        raise ValueError("Invalid example case name")
                    for extension in (".in", ".out"):
                        wanted.append(
                            (folder / "tests" / (name + extension))
                            .read_text(encoding="utf-8-sig")
                            .rstrip("\n")
                        )
            omission = manifest.get("examples_omitted")
            if omission is not None:
                # No-input constructive tasks can require an output larger than
                # the archive's stored-fixture limit. Do not invent a short answer.
                if (
                    not isinstance(omission, dict)
                    or not isinstance(omission.get("reason"), str)
                    or not omission["reason"].strip()
                    or omission.get("input") != "none"
                    or type(omission.get("output_bytes")) is not int
                    or omission["output_bytes"] <= 65536
                    or manifest.get("judging") != "checker"
                    or not manifest["cases"]
                    or any(
                        not isinstance(case.get("generator"), str)
                        or not case["generator"].strip()
                        or case.get("example")
                        for case in manifest["cases"]
                    )
                    or wanted
                ):
                    raise ValueError("Invalid no-input large-output example omission")
            if not wanted and omission is None:
                raise ValueError("At least one stored example is required")
            if [value.rstrip("\n") for value in reference["examples"]] != wanted:
                add(
                    reference["path"],
                    1,
                    "example_tests",
                    "Untagged code blocks must match example inputs/outputs from tests.json, in order",
                )
        except (OSError, UnicodeError, ValueError, KeyError, TypeError) as error:
            add(manifest_path, 1, "example_manifest", "Cannot validate examples: " + str(error))
    return issues


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("problems", nargs="*")
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument(
        "--report", type=Path, help="Optional JSON report path; write-ups are never changed"
    )
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        folders = select_folders(root, args.problems)
        if not folders:
            raise ValueError("No problem folders selected")
    except ValueError as error:
        parser.exit(2, str(error) + "\n")
    issues = [issue for folder in folders for issue in check_problem(folder, root)]
    for issue in issues:
        print(f"{issue.file}:{issue.line}: {issue.code}: {issue.message}")
    failed = {Path(issue.file).parts[1] for issue in issues}
    report = {
        "problems": len(folders),
        "readmes": len(folders) * len(DOCS),
        "passed_problems": len(folders) - len(failed),
        "failed_problems": sorted(failed),
        "passed": not issues,
        "issues": [vars(issue) for issue in issues],
    }
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    print(
        f"README structure: {len(folders)} problems, {len(folders) * len(DOCS)} write-ups, {len(issues)} errors"
    )
    return int(bool(issues))


if __name__ == "__main__":
    raise SystemExit(main())
