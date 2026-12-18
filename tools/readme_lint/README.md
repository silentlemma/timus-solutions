# README structure checker

```bash
make lint-readme 1209
make lint-readme 1001 1293 1409
make lint-readme PROBLEMS="1001 1293 1409"
make lint-readme
make lint 1209
```

`make lint-readme` checks all four write-ups of each selected problem. With
no selection, it checks every problem folder. It uses only Python 3.8+ and
the standard library, without Docker, network requests or credentials.
`make lint` runs this check first, then the pinned source checks in Docker.
A README failure stops that invocation before source checks begin.

The checker follows the write-up template in [CONTRIBUTING.md](../../CONTRIBUTING.md):

- Four header lines, separated by blank lines: problem number and nonempty
  title; exact Timus link, localized numeric difficulty and approach tags;
  one prose line crediting the original author or contest; language links.
- Required level-two sections in order: Task, Input, Output, Checking,
  Examples, Solution, Language notes, Solutions. The optional Optimized
  solutions explanation comes between Solution and Language notes.
- Localized headings are mapped to these roles. Established synonyms such
  as Chinese `检查` / `评测方式` and Spanish `Evaluación` / `Comprobación`
  are accepted. Duplicate or empty required sections, skipped heading levels
  and different heading structures between translations are errors.
- Additional sections are allowed at matching positions in the translations;
  their heading depth and position are compared, without guessing whether
  their titles mean the same thing. Additional explanatory subsections and
  localized example headings are allowed. Fenced code and HTML comments
  do not introduce structural headings.
- Distinct optimized implementations need an explanation and Simple then
  Optimized solution tables. An accepted base can stand alone: an optimized
  filename or duplicate implementation is never required just for coverage.
- Tables have eight columns and one row per local solution source. Files,
  table groups, row order, compiler labels, approach, complexity, verdict,
  paired time/memory and submission IDs must agree across translations.
  Generator files ending in `_table.py` are not solution rows.
- Untagged fenced blocks are reserved for Examples. They match stored example
  inputs/outputs from `tests/tests.json` in order, and all translations share
  those blocks. CRLF/LF is normalized for comparison; spaces remain significant.
- Solution filenames and recognizable submission references belong only in
  solution-table rows. This includes inline code, Markdown links, prose,
  other tables and code fences outside example I/O. Use language/role names
  such as "the simple Go version" in the explanation instead of repeating IDs.
  Generator names ending in `_table.py`, test/input/output filenames and actual
  example I/O remain allowed. Explicit `#` / `№` markers, English, Russian,
  Spanish and Chinese receipt labels, and `getsubmit.aspx` source links are
  recognized. Unmarked integers are not guessed to be submission IDs, even
  when they happen to equal an ID in a table. Markers and prose labels require
  at least five digits to avoid mistaking four-digit problem numbers for IDs;
  explicit submission URLs also recognize older, smaller IDs.

The checker reads but never rewrites README files, sources or test data.
Origin attribution, translation meaning, algorithm correctness, complexity
claims and actual Accepted/rating evidence still require their existing review
or audit; this checker does not manufacture those approvals.

For source-only workspaces, such as isolated submission candidates, use
`make lint-code 1209 QUALITY_ROOT=/path/to/candidates`. This is the same pinned
source check as `make lint`, without requiring README files in the workspace.
Normal archive validation should use `make lint`.

An optional machine-readable report can be saved outside tracked files:

```bash
python tools/readme_lint/readme_lint.py 1209 --report .run/readme-lint/report.json
python -B -m unittest discover -s tools/readme_lint -v
```

Exit codes: 0 means no findings, 1 means structural findings, and 2 means an
invalid or missing problem selection. The CLI also accepts `--root` to check
another archive checkout.
