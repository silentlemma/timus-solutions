# How the repository is organised

This document describes how problems, write-ups, solutions and tests are laid
out and which rules they follow. Every problem in the repository follows it.

## Layout

```
README.md                         overview and the list of problem ranges
solutions/1000-1099/README.md               the problems of the range: titles, tags, languages
solutions/1000-1099/1005/README.md          write-up in English
solutions/1000-1099/1005/README.ru.md       the same in Russian, Chinese and Spanish
solutions/1000-1099/1005/README.zh.md
solutions/1000-1099/1005/README.es.md
solutions/1000-1099/1005/1005_<approach>.<ext>   solutions
solutions/1000-1099/1005/1005_<approach>_table.py  generator of a table in the solutions, if any
solutions/1000-1099/1005/tests/             own tests (see "Tests")
tools/testing/run_tests.py                      test runner (see "Running the tests")
```

Problems are grouped by hundreds, so that no folder holds more entries than
GitHub can list. The folder of a problem appears when it has a write-up and at
least one accepted solution. Problem numbers are the Timus problem numbers.

## Write-ups

The English write-up is written first; the other languages are translations of
it. A write-up never reproduces the text, the story or the characters of the
original statement: it describes the algorithmic task in its own words and
links to the original problem.

```markdown
# NNNN. <Own short title>

[Timus NNNN](<link>) · difficulty <Timus rating> · <tags>

Original problem from <contest> | by <author>.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task
Given ... Find ... — precise, with all constraints (strict / non-strict
inequalities, value ranges, sizes), time limit and memory limit.

## Input
## Output

## Checking
Token by token | line by line | absolute/relative error ≤ ε | any valid
answer, and what the checker verifies.

## Examples
The tests marked `"example": true` in tests.json, in the same order: for each,
the input and the output as fenced code blocks, with the exact file contents.

## Solution
Idea, algorithm, why it is correct (sketch), complexity, pitfalls.
Alternative approaches in a line each, if any. This section explains the
simple solutions.

## Optimized solutions
Only when there are optimized solutions (see "Simple and optimized
solutions"): what they do differently from the simple ones and why it is
faster or lighter.

## Language notes
What differs between languages: e.g. "the greedy passes in C++ and Go but
needs the O(n log n) version in Python", "Java 8 needs fast input".

## Solutions
Table: file · language · approach · complexity · verdict · time · memory ·
submission.
With optimized solutions, two tables under "### Simple" and "### Optimized".
```

Fenced code blocks without a language tag are reserved for the examples: the
plain blocks of a write-up are exactly the inputs and outputs of its examples.
Any other code in a write-up carries a language tag (` ```cpp `, ` ```text `,
...). The "Checking" section states the same rule as `judging` in tests.json.

A write-up is **self-sufficient**: a reader who has only the write-up (and not
the original statement) can solve the problem.

The range page (`solutions/1000-1099/README.md`) and the list in the main README are
generated from the write-ups; they are not edited by hand.

## Solutions

### Languages

| Extension | Timus compiler | Notes |
|-----------|----------------|-------|
| `.cpp` | G++ 13.2 x64 | |
| `.go` | Go 1.14 x64 | no generics, no `min`/`max` builtins |
| `.py` | Python 3.12 x64 or PyPy 3.10 x64 | the same source; the table of solutions says which one was accepted |
| `.java` | Java 1.8 | Java 8 only; exactly one public class, `public class Main` (the runner compiles the file as `Main.java`) |
| `.rs` | Rust 1.75 x64 | standard library only; mind the stack size for deep recursion |

### File names

`NNNN_<approach>.<ext>`, where `<approach>` is one or more tags from the list
below joined with `_`, e.g. `1589_astar_bidirectional.cpp`, `1005_dp.go`. Two
solutions of a problem in the same language differ in the approach part of the
name. The suffix is present even when a problem has a single approach.

An optimized solution that uses the same approach as a simple one in the same
language adds `_optimized`: `1001_math.cpp` and `1001_math_optimized.cpp`.
An optimized solution with an approach of its own is named by its tags, like
any other solution.

Every file is a complete program: it reads standard input and writes standard
output, exactly as submitted to the judge.

`NNNN_<approach>_table.py`, when present, is not a solution: it prints a table
that the solutions of that approach hold (see "Tables" below). The test runner
skips it.

### Simple and optimized solutions

Every problem has **simple** solutions: the clearest correct program that
passes, written for a reader. They read the input with the usual means of the
language (`scanf` or `cin`, `bufio` with `fmt.Fscan`, `BufferedReader` with
`StringTokenizer` or `StreamTokenizer`, `read_to_string`, `sys.stdin`), use the
standard library and ordinary integer types, and take the most direct
algorithm that fits the limits.

**Optimized** solutions stand next to meaningful simple versions when their
distinct, accepted code meets the shared [rating criteria](docs/RATING_CRITERIA.md).
The write-up explains the measured gain and any tradeoff, and each non-obvious
optimization carries a comment. Preserve the simple version even when a more
complicated implementation performs better.

When both programs use the same algorithm, the faster implementation adds
`_optimized` to the approach name. Different algorithms use their own
approach tags. The write-up describes which version is the base solution
and which is faster. A meaningful simple solution is retained alongside
its distinct optimized counterpart.

Identical source files are not duplicated. If the base implementation
already meets the rating target, its existing file suffices; another
implementation is not needed just for an optimized filename. A distinct
implementation meeting the shared criteria may still stand next to it.
Coverage and rating reports also use the existing accepted base program.

The five language families are C++, Go, Java, Python/PyPy and Rust.
Only the languages offered by the problem's submission form are required;
unavailable languages are excluded and receive no unjudgeable ports.

Use [Rating criteria](docs/RATING_CRITERIA.md) as the source of truth for all five
languages: top 10 or top 15%, with a comparison against the first, second
or third eligible rival instead when the exact compiler version has 1-10
rival submissions. Rival times below 0.015 s are excluded before counting. Memory
below 1024 KB is excluded from either comparison. The document defines
reference selection, ties, compiler fallbacks, Accepted evidence and README
asterisks. Keep the marker and its translated explanation consistent across
all four write-ups; do not infer a rating from missing data.

When the simple algorithm does not fit the limits in some language, that
language has only the optimized solution, and the language notes say so.

### Code style

- **Comments** explain what is not obvious: one comment is at most 3 lines; no
  commented-out code; English only. The full explanation belongs to the
  write-up.
- **Line length**: at most 100 characters, code and comments alike.
- **No problem number** in the code: not in identifiers, literals or strings.
- **No magic numbers**: a number outside [-256, 256] is a named constant whose
  name tells what it is (`MAX_COORD = 32000`, `MOD = 10**9 + 7`); smaller
  literals may stay bare.
- **Tables**: a solution computes what it needs. When that is too slow and it
  holds a table instead, the table names its source in a comment: an OEIS
  number for a known sequence, the statement for data given there, or a
  generator `NNNN_<approach>_table.py` next to the solutions that prints the
  table from scratch, however slowly. Results of an offline search, packed
  or encoded data always come with such a generator.
- **No hardcoding**: the code never special-cases particular inputs, such as
  values from the examples or the tests.
- **Formatting**: the standard formatter of the language (`gofmt`,
  `clang-format` with the repository's `.clang-format` for C++ and Java,
  `ruff format`, `rustfmt`).
- **Warnings**: the code builds without warnings with the judge's compiler.

### Tags

Tags name approaches; they appear in file names and in the write-ups. Use these
only, and extend the list here when a new one is needed.

`adhoc`, `astar`, `backtracking`, `bfs`, `bidirectional`, `binary_search`,
`bitmask`, `bruteforce`, `combinatorics`, `constructive`, `dfs`, `dijkstra`,
`dp`, `dsu`, `fenwick`, `flow`, `games`, `geometry`, `graphs`, `greedy`,
`hashing`, `implementation`, `interactive`, `linear_programming`,
`local_search`, `math`, `matching`, `matrix`, `meet_in_middle`,
`number_theory`, `parsing`, `prefix_sums`, `probability`, `segment_tree`,
`shortest_paths`, `simulation`, `sorting`, `sqrt_decomposition`, `strings`,
`suffix_structures`, `ternary_search`, `trees`, `two_pointers`.

### Verdicts

- A solution is published once the judge **accepts** it; the table of solutions
  shows the compiler, time and memory of that run and its submission number.
  The source of that submission on Timus is the file in the repository, byte
  for byte up to line endings: any change to a file, even a comment or
  formatting, needs a new submission.
- A solution that **exceeds the time or memory limit** may be kept as an
  exception, when it is a meaningful correct approach that does not fit the
  limits (e.g. a 256 KB memory limit that a language runtime cannot meet). The
  table marks it `TLE` / `MLE` with the failed test and a note. It passed only
  the tests before that one and is not claimed to be correct on the others.
- Solutions with **wrong answer, runtime error or compilation error** are never
  kept.

## Tests

`tests/` in the folder of a problem holds tests of our own, not copied from the
original statement: hand-made cases, edge cases and, when useful, generated
large cases. They are a quick check, not a replacement for the judge, whose
hidden tests are much stronger.

### Files

- `<name>.in` / `<name>.out`: input and expected output, byte for byte. Text
  files with LF line endings and a final newline, at most 64 KB each; anything
  larger is generated. Outputs have no trailing spaces; inputs may have them,
  to test how solutions handle whitespace. With `exact` judging the
  whitespace is part of the answer: outputs may keep trailing spaces, and a
  file may end without a final newline.
- All test files are UTF-8. When the judge gives the input in a single-byte
  legacy encoding (e.g. cp437 box-drawing characters), the tests still store
  it in UTF-8, so that it is readable here, and `input_encoding` in tests.json
  names the encoding: the runner converts the inputs before running the
  solutions and the checker, and reads the outputs of the solutions in the
  same encoding.
- `tests.json`: how outputs are compared and the list of tests.
- `checker.py`: required when `judging` is `checker`.
- `gen.py`: required when some test is generated.

### tests.json

```json
{
  "judging": "tokens",
  "reference": "1000_math.cpp",
  "cases": [
    { "name": "01", "example": true, "note": "basic case" },
    { "name": "04", "note": "the sum does not fit in 32 bits" },
    { "name": "big1", "generator": "1 200000", "note": "maximal size, random" }
  ]
}
```

| Field | Meaning |
|-------|---------|
| `judging` | how an output is compared with the expected one (below) |
| `reference` | the solution that produces expected outputs of generated tests; required if any test is generated |
| `input_encoding` | optional: the encoding the solutions read the inputs and write the outputs in, e.g. `cp437` |
| `cases[].name` | file name without extension |
| `cases[].example` | shown in the "Examples" section of the write-ups |
| `cases[].format_only` | optional boolean: an official example explicitly illustrating only output format; requires `example: true`, `judging: checker`, and stored files |
| `cases[].note` | what the test checks; required |
| `cases[].generator` | arguments of `gen.py`; the test has no files, its input is generated |

### Judging modes

| Mode | Comparison |
|------|------------|
| `tokens` | the outputs are equal as sequences of whitespace-separated tokens (default) |
| `lines` | the outputs have the same lines, each compared as a sequence of tokens |
| `exact` | equality of decoded text after universal-newline normalization and removal of trailing whitespace from each whole output; internal spaces and line breaks remain significant |
| `float:<eps>` | tokens; numeric tokens may differ by absolute or relative error ≤ `eps` |
| `checker` | `checker.py` decides (problems with several valid answers) |

### Checker

```
python checker.py <input file> <expected output file> <output file>
```

Exit code 0 means accepted, 1 means wrong answer; a short reason is printed to
standard output. The checker uses only the Python standard library. The stored
`.out` files must pass their own checker, except examples explicitly marked
`format_only: true` because the official statement says their output is only a
format illustration. Keep that output exact and explain this in the write-up.
The exception only skips the stored-answer self-check: every actual solution
output still goes through the checker and must solve the complete task.

### Generator

```
python gen.py <arguments from tests.json>
```

Prints one test input to standard output. It is deterministic: the same
arguments always give the same input (seeded randomness only). The expected
output is produced by the `reference` solution when the tests are run.

## Formatting and linting

Requirements are Docker with Linux containers, Python 3.8+ and GNU Make.
The commands build a cached amd64 tool image on first use and run all
formatters and checks inside it.

```bash
make format
make lint
make lint-comments
make format 1352
make lint 1352
make format 1352 1700
make lint 1352 1700
make format PROBLEMS="1352 1700 1981 2148"
make lint PROBLEMS="1352 1700 1981 2148"
make lint LANGUAGES="python rust" JOBS=2
```

Numbers after a quality target restrict it to those problems; `PROBLEMS=`
remains supported. With no selection, the target checks the whole archive.
Unknown positional words and conflicting selections are rejected before any
formatter runs. The private submission queue uses the same targets on isolated
copies of the explicitly selected candidates, then snapshots the checked bytes.

The image definition pins its base images by digest and its additional
tools by version. The golangci-lint archive is verified against its
published SHA-256. Updating tools is an explicit repository change.
The runtime uses Debian Bookworm to keep GCC 13.2 headers compatible with glibc.

| Language | Compiler/runtime | Formatter | Lint |
|----------|------------------|-----------|------|
| C++ | GCC 13.2.0 | clang-format 23.1.3 | compiler warnings as errors |
| Go | Go 1.14.15 | matching gofmt | golangci-lint 1.40.1 with govet, staticcheck, ineffassign and unused |
| Java | Java 8 | clang-format 23.1.3 | javac -Xlint:all -Werror |
| Python | CPython 3.12 | Ruff 0.15.18 | ruff check |
| Rust | Rust 1.75.0 | matching rustfmt | compiler warnings as errors |

With no problem filter, the commands cover every problem, its generators
and checkers, the Python entry points, and the quality tools themselves.
Solutions are checked independently because many files share a main
entry point. Hidden work and cache directories are excluded.

Selected files are sent to an isolated container workspace in one archive.
This avoids slow per-file operations on Windows Docker mounts. Lint leaves
the original files untouched. Format results are applied atomically per
file after validating their hashes and the unchanged input snapshot.
Executable modes are retained. Containers run sequentially with one CPU,
a 1 GiB memory limit and network access disabled. JOBS controls the number
of checks inside that limit. The host requires no language
compilers, formatters or linter packages. Credentials are not passed into
the container. The authenticated metrics auditor lives in the private
education repository.

Formatting retains comments and verifies that comment words survive.
Code files use UTF-8 and LF, as declared by .gitattributes. Formatter
configuration explicitly selects LF, and the runner normalizes remaining
CRLF line endings when formatting. Escaped string contents are preserved.
A lint run reports CRLF without modifying the source.

Comments and Python docstrings must use English. Comment scanning handles
quoted and raw strings, Rust lifetimes and nested Rust block comments.
String literals are excluded so that required non-English output remains
valid. Non-English scripts and confidently identified non-English prose
are reported. Short technical labels and ambiguous language detections
still require human review. Lingua 2.1.1 supplies the offline classifier.

Each invocation writes a report under .run/code-quality/. The formatting
report records old and new SHA-256 values for changed files. Changes to an
Accepted source require exact-source acceptance evidence before its
documented submission and measurement pair can be updated.

## Running the tests

See [Testing](docs/TESTING.md) for isolated runs, retained failures and `make clean`.

Requirements: [Docker](https://www.docker.com) and Python 3.8+.

```bash
python tools/testing/run_tests.py 1000                 # all solutions of problem 1000
python tools/testing/run_tests.py 1000 --only .py      # solutions whose file name contains ".py"
python tools/testing/run_tests.py 1000 --pypy          # Python solutions under PyPy instead of CPython
```

Every solution is built and run in the official Docker image of the language
version the judge uses, with warnings treated as errors:

| Language | Image | Build |
|----------|-------|-------|
| C++ | `gcc:13.2` | `g++ -O2 -Wall -Wextra -Werror` |
| Go | `golang:1.14` | `go vet`, `go build` |
| Python | `python:3.12-slim` (or `pypy:3.10-slim`) | — |
| Java | `eclipse-temurin:8-jdk` | `javac -Xlint:all -Werror` |
| Rust | `rust:1.75-slim` | `rustc -O --edition 2021 -D warnings` |

Generators and checkers run in `python:3.12-slim`.

## Commits

One problem per commit, in increasing order of problem numbers. A commit adds
the write-ups, solutions and tests of one problem and updates the generated
lists.

```
NNNN: <title>

A paragraph about the solution: algorithm, key ideas, complexity.

A paragraph about the solutions: languages and approaches.
```

## Licenses

- Code (solutions, tests, `tools/testing/run_tests.py`) is licensed under the MIT License
  ([LICENSE](LICENSE)).
- Write-ups (`README*.md` of the problems) are licensed under CC BY 4.0
  ([LICENSE-TEXTS.md](LICENSE-TEXTS.md)).
- Problems are taken from Timus Online Judge; each write-up links to the
  original problem. The original statements are not included.
