.PHONY: lint format lint-comments lint-readme lint-code test clean

PYTHON ?= python
QUALITY_TARGETS := lint format lint-comments lint-readme lint-code test clean
POSITIONAL_PROBLEMS := $(filter-out $(QUALITY_TARGETS),$(MAKECMDGOALS))
PROBLEMS ?= $(POSITIONAL_PROBLEMS)
LANGUAGES ?= cpp go java python rust
JOBS ?= 2
QUALITY_ROOT ?= .

ifneq ($(strip $(filter $(QUALITY_TARGETS),$(MAKECMDGOALS))),)
ifneq ($(strip $(POSITIONAL_PROBLEMS)),)
NON_DIGITS := $(subst 0,,$(subst 1,,$(subst 2,,$(subst 3,,$(subst 4,,$(subst 5,,$(subst 6,,$(subst 7,,$(subst 8,,$(subst 9,,$(POSITIONAL_PROBLEMS)))))))))))
ifneq ($(strip $(NON_DIGITS)),)
$(error Expected problem numbers after a quality target, got: $(POSITIONAL_PROBLEMS))
endif
ifneq ($(sort $(PROBLEMS)),$(sort $(POSITIONAL_PROBLEMS)))
$(error Use positional problem numbers or PROBLEMS=, not conflicting selections)
endif
.PHONY: $(POSITIONAL_PROBLEMS)
$(POSITIONAL_PROBLEMS):
	@:
endif
endif

lint: lint-readme
	$(PYTHON) tools/code_quality/code_quality.py lint $(PROBLEMS) --languages $(LANGUAGES) --jobs $(JOBS) --root "$(QUALITY_ROOT)"

lint-code:
	$(PYTHON) tools/code_quality/code_quality.py lint $(PROBLEMS) --languages $(LANGUAGES) --jobs $(JOBS) --root "$(QUALITY_ROOT)"

lint-readme:
	$(PYTHON) tools/readme_lint/readme_lint.py $(PROBLEMS) --root "$(QUALITY_ROOT)"

format:
	$(PYTHON) tools/code_quality/code_quality.py format $(PROBLEMS) --languages $(LANGUAGES) --jobs $(JOBS) --root "$(QUALITY_ROOT)"

lint-comments:
	$(PYTHON) tools/code_quality/code_quality.py comments $(PROBLEMS) --languages $(LANGUAGES) --root "$(QUALITY_ROOT)"

test:
	$(PYTHON) -B tools/testing/run_tests.py $(PROBLEMS)

clean:
	$(PYTHON) -B tools/testing/run_tests.py --clean $(PROBLEMS)
