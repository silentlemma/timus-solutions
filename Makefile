.PHONY: lint format lint-comments

PYTHON ?= python
QUALITY_TARGETS := lint format lint-comments
POSITIONAL_PROBLEMS := $(filter-out $(QUALITY_TARGETS),$(MAKECMDGOALS))
PROBLEMS ?= $(POSITIONAL_PROBLEMS)
LANGUAGES ?= cpp go java python rust
JOBS ?= 2
QUALITY_ROOT ?= .

ifneq ($(strip $(filter $(QUALITY_TARGETS),$(MAKECMDGOALS))),)
ifneq ($(strip $(POSITIONAL_PROBLEMS)),)
NON_DIGITS := $(subst 0,,$(subst 1,,$(subst 2,,$(subst 3,,$(subst 4,,$(subst 5,,$(subst 6,,$(subst 7,,$(subst 8,,$(subst 9,,$(POSITIONAL_PROBLEMS)))))))))))
ifneq ($(strip $(NON_DIGITS)),)
$(error Expected problem numbers after lint/format, got: $(POSITIONAL_PROBLEMS))
endif
ifneq ($(sort $(PROBLEMS)),$(sort $(POSITIONAL_PROBLEMS)))
$(error Use positional problem numbers or PROBLEMS=, not conflicting selections)
endif
.PHONY: $(POSITIONAL_PROBLEMS)
$(POSITIONAL_PROBLEMS):
	@:
endif
endif

lint:
	$(PYTHON) code_quality.py lint $(PROBLEMS) --languages $(LANGUAGES) --jobs $(JOBS) --root "$(QUALITY_ROOT)"

format:
	$(PYTHON) code_quality.py format $(PROBLEMS) --languages $(LANGUAGES) --jobs $(JOBS) --root "$(QUALITY_ROOT)"

lint-comments:
	$(PYTHON) code_quality.py comments $(PROBLEMS) --languages $(LANGUAGES) --root "$(QUALITY_ROOT)"
