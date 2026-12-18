# Running the tests

Use Python 3.8 or later and Docker with Linux containers. Run the following
commands at the root of the checkout.

```sh
make test 1000 1001
python tools/testing/run_tests.py 1005 --only .py
python tools/testing/run_tests.py 1005 --pypy
python tools/testing/run_tests.py 1005 --keep
make clean 1005
make clean
```

The runner reads sources and fixtures from `solutions/<range>/<problem>/`.
It builds and tests each selected program with the
[judge toolchains](../CONTRIBUTING.md#running-the-tests). See the
[fixture format](../CONTRIBUTING.md#tests) for generated cases and checkers.

Each invocation uses a separate directory per problem in `.run/tests/`.
Successful runs remove their files automatically. Failures and runs with
`--keep` print the saved directory. It contains the inputs, expected output,
and diagnostics for each program. Copy anything needed elsewhere before
cleaning up.

`make clean` removes only saved runs owned by this runner. Pass problem
numbers to select specific tasks. It leaves active runs, interrupted runs
still marked active, arbitrary files in `.run/`, and quality reports alone.
Inspect interrupted directories manually after checking that no test is
using them.

Run the offline regression tests with
`python -B -m unittest discover -s tools/testing` and
`python -B -m unittest discover -s tools/readme_lint`.
