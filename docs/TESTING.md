# Local development and testing

## Prerequisites

Use Git, GNU Make and Python 3.8 or later. The host scripts need only the
Python standard library. Install [Docker](https://docs.docker.com/get-started/get-docker/)
and start a local Linux container engine to run solutions or check their code.

- **Linux** — On Debian or Ubuntu, `sudo apt install git make python3`
  installs the host tools. Install Docker Engine and verify that your user
  can run `docker info`.
- **macOS** — Install the command line tools with `xcode-select --install`.
  Check `make --version` and `python3 --version`. Install Python 3 if needed
  and start Docker Desktop. The quality image targets `linux/amd64`, so ARM
  hosts need support for running that architecture.
- **Windows** — Install Git, Python 3 and GNU Make on `PATH`, then start
  Docker Desktop in Linux container mode. In PowerShell, check
  `python --version`, `make --version` and `docker info`. Alternatively use
  the Linux instructions inside WSL with Docker integration enabled.

Use `python` on Windows and `python3` elsewhere, or select an interpreter
with `make doctor PYTHON=/path/to/python`. Run Make from the checkout root.

## First run

```sh
git clone https://github.com/silentlemma/timus-solutions.git
cd timus-solutions
make help
make doctor
make setup
make check
```

`make doctor` checks that the Docker engine is reachable and lists missing
images without downloading anything. `make setup` pulls missing test images
and builds the quality image if absent. Add `PYPY=1` to include PyPy.
The initial download and build can take several gigabytes of disk space.
You can also skip setup and let individual commands prepare images on demand.
The quality image installs its dependencies inside Docker. There is no host
`pip install` step.

`make check` runs lint and tests on problem 1000. Expect four write-ups with
zero errors and an `OK` line for each solution. For a smaller first run use
`make test 1000 ONLY=.py`. No account or API keys are needed. The containers
run code with networking disabled. Use a trusted checkout and keep sensitive
files outside it, since the test runner mounts the checkout read-only.

## Commands

| Command | What it does |
| --- | --- |
| `make test` | Run all solutions for problem 1000 |
| `make test 1000 1001` | Run every solution for both problems |
| `make test 1005 ONLY=.py PYPY=1` | Select Python filenames and run them under PyPy |
| `make test 1005 KEEP=1` | Keep inputs, outputs and diagnostics even on success |
| `make test-all` | Run the entire archive, which can take hours |
| `make test-tools` |
