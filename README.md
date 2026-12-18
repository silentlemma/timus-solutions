# Timus solutions

Solutions to the problems of [Timus Online Judge](https://acm.timus.ru), with
explanations written for people who learn algorithms.

For every problem there is:

- a **write-up** in English, Russian, Chinese and Spanish: the task in our own
  words, examples, the idea of the solution, why it works, its complexity and
  the usual pitfalls;
- **solutions** in C++, Go, Python, Java and Rust, each accepted by the Timus
  judge, sometimes with several approaches;
- **tests** of our own, with a runner that builds every solution with the
  compiler version the judge uses.

## Problems

<!-- index:start -->
| Range | Problems |
|-------|----------|
| [1000–1099](solutions/1000-1099/) | 100 problems |
| [1100–1199](solutions/1100-1199/) | 100 problems |
| [1200–1299](solutions/1200-1299/) | 100 problems |
| [1300–1399](solutions/1300-1399/) | 100 problems |
| [1400–1499](solutions/1400-1499/) | 100 problems |
| [1500–1599](solutions/1500-1599/) | 100 problems |
| [1600–1699](solutions/1600-1699/) | 100 problems |
| [1700–1799](solutions/1700-1799/) | 100 problems |
| [1800–1899](solutions/1800-1899/) | 98 problems |
| [1900–1999](solutions/1900-1999/) | 100 problems |
| [2000–2099](solutions/2000-2099/) | 100 problems |
| [2100–2199](solutions/2100-2199/) | 100 problems |
| [2200–2299](solutions/2200-2299/) | 28 problems |
<!-- index:end -->

Each folder `solutions/1000-1099/1005/` holds the write-ups (`README.md`,
`README.ru.md`, `README.zh.md`, `README.es.md`), the solutions
(`1005_dp.cpp`, `1005_dp.go`, ...) and the tests (`tests/`).

The best way to use this repository is to try a problem on Timus first, then
read the write-up, and only then the code.

## Performance goals

[Rating criteria](docs/RATING_CRITERIA.md) defines the shared goals for all five
languages, the memory exception below 1024 KB, small-cohort comparisons and
the meaning of asterisks in solution tables.

[Implementation roles and tables](docs/IMPLEMENTATION_POLICY.md) defines the basic and
optimized sets, useful alternative algorithms and evidence for a separate fast file.

## Formatting and linting

```bash
make format
make lint
make lint-comments
make lint PROBLEMS="1000 1001"
```

These commands run pinned Docker tools for all five languages, preserve
comments, and check that comment prose uses English. See [Formatting and linting](CONTRIBUTING.md#formatting-and-linting)
for dependencies, language filters and reports.

## Running the tests

Requirements: [Docker](https://www.docker.com) and Python 3.8+.

```bash
make test 1005                          # every solution of problem 1005
python tools/testing/run_tests.py 1005 --only .py     # solutions whose file name contains ".py"
python tools/testing/run_tests.py 1005 --pypy         # Python solutions under PyPy
```

To check your own solution, put it into the problem folder under a name like
`1005_mine.cpp` and run the tests of that problem. See
[Testing](docs/TESTING.md) for retaining diagnostics and cleaning up saved runs.

## How this repository is made

The write-ups, solutions and tests are written with Claude by Anthropic and
reviewed by a person. Every solution is submitted to Timus and published only
after it is accepted (rare exceptions are marked in the table of solutions).
The original problem statements are not reproduced: each write-up describes
the task in its own words and links to the original.

This project is not affiliated with Timus Online Judge.

## License

Code (solutions, tests, tools) is licensed under the [MIT License](LICENSE);
the write-ups under [CC BY 4.0](LICENSE-TEXTS.md).
