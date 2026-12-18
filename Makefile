.DEFAULT_GOAL := help
ifeq ($(OS),Windows_NT)
PYTHON ?= python
else
PYTHON ?= python3
endif
PY := "$(PYTHON)" -B
QUALITY_TARGETS := lint format lint-comments lint-readme lint-code test check clean
UTILITY_TARGETS := help doctor setup test-tools test-all
.PHONY: $(QUALITY_TARGETS) $(UTILITY_TARGETS)
POSITIONAL_PROBLEMS := $(filter-out $(QUALITY_TARGETS) $(UTILITY_TARGETS),$(MAKECMDGOALS))
PROBLEMS ?= $(POSITIONAL_PROBLEMS)
LANGUAGES ?= cpp go java python rust
JOBS ?= 2
QUALITY_ROOT ?= .
FORMAT_REPORT := $(QUALITY_ROOT)/.run/code-quality/format-report.json
PYPY_FLAG := $(if $(filter 1,$(PYPY)),--pypy)
TEST_FLAGS := $(strip $(if $(ONLY),--only "$(ONLY)") $(if $(filter 1,$(KEEP)),--keep) $(PYPY_FLAG))
PROBLEM_PATTERN := [0-9][0-9][0-9][0-9]
SAMPLE := $(or $(strip $(PROBLEMS)),1000)

ifneq ($(strip $(filter $(QUALITY_TARGETS),$(MAKECMDGOALS))),)
ifneq ($(strip $(POSITIONAL_PROBLEMS)),)
NON_DIGITS := $(subst 0,,$(subst 1,,$(subst 2,,$(subst 3,,$(subst 4,,$(subst 5,,$(subst 6,,$(subst 7,,$(subst 8,,$(subst 9,,$(POSITIONAL_PROBLEMS)))))))))))
ifneq ($(strip $(NON_DIGITS)),)
$(error Expected problem numbers, got: $(POSITIONAL_PROBLEMS))
endif
ifneq ($(sort $(PROBLEMS)),$(sort $(POSITIONAL_PROBLEMS)))
$(error Use positional problem numbers or PROBLEMS=, not conflicting selections)
endif
.PHONY: $(POSITIONAL_PROBLEMS)
$(POSITIONAL_PROBLEMS):
	@:
endif
endif

define USAGE
Timus solutions - run commands from the repository root
  make doctor             Check Python, Docker and cached images
  make setup              Prepare test and lint images, optional PYPY=1
  make test               Test problem 1000 in all five languages
  make test 1000 1001     Run selected problems, optional ONLY=.py KEEP=1
  make test-all           Run the entire archive, which can take hours
  make test-tools         Run offline unit tests without Docker
  make check 1000         Lint and test, default problem 1000
  make lint 1000          Check write-ups, formatting, comments and code
  make lint-readme 1000   Check write-ups without Docker
  make lint-code 1000     Check code only, optional LANGUAGES=python
  make lint-comments 1000 Check English comments
  make format 1000        Rewrite selected code in place
  make clean 1000         Remove saved test runs for this problem
Omitting numbers for lint, format or clean selects the whole archive.
endef

help:
	@$(info $(USAGE))echo See docs/TESTING.md for setup and examples.

doctor setup:
	$(PY) tools/dev_env.py $@ $(PYPY_FLAG)

test-tools:
	$(PY) -m unittest discover -s tools
	$(PY) -m unittest discover -s tools/testing
	$(PY) -m unittest discover -s tools/readme_lint

check:
	$(MAKE) lint test PROBLEMS="$(SAMPLE)"

lint: lint-readme

lint lint-code:
	$(PY) tools/code_quality/code_quality.py lint $(PROBLEMS) --languages $(LANGUAGES) --jobs $(JOBS) --root "$(QUALITY_ROOT)"

lint-readme:
	$(PY) tools/readme_lint/readme_lint.py $(PROBLEMS) --root "$(QUALITY_ROOT)"

# Create the shared report as the host user before Docker writes to it.
format:
ifneq ($(OS),Windows_NT)
	@mkdir -p "$(QUALITY_ROOT)/.run/code-quality"
	@test -e "$(FORMAT_REPORT)" || touch "$(FORMAT_REPORT)"
endif
	$(PY) tools/code_quality/code_quality.py format $(PROBLEMS) --languages $(LANGUAGES) --jobs $(JOBS) --root "$(QUALITY_ROOT)"

lint-comments:
	$(PY) tools/code_quality/code_quality.py comments $(PROBLEMS) --languages $(LANGUAGES) --root "$(QUALITY_ROOT)"

test:
	$(foreach n,$(SAMPLE),$(if $(wildcard solutions/????-????/$(n)/tests/tests.json),,$(error No test manifest for problem $(n))))
	$(PY) tools/testing/run_tests.py $(SAMPLE) $(TEST_FLAGS)

test-all:
	$(if $(strip $(PROBLEMS)),$(error Use make test to select individual problems))
	$(PY) tools/testing/run_tests.py $(notdir $(wildcard solutions/????-????/$(PROBLEM_PATTERN))) $(TEST_FLAGS)

clean:
	$(PY) tools/testing/run_tests.py --clean $(PROBLEMS)
