.DEFAULT_GOAL := help
SH := $(wildcard bin/* lib/*.sh)
.PHONY: help setup fmt lint typecheck test check build clean

help: ## Show targets
	@grep -E '^[a-zA-Z_-]+:.*## ' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*## "}{printf "  %-14s %s\n",$$1,$$2}'

setup: ## Verify tools are installed
	@for t in shellcheck shfmt; do command -v $$t >/dev/null || { echo "missing $$t (brew install $$t)"; exit 1; }; done

fmt: ## Format (shfmt, .editorconfig)
	shfmt -w $(SH)

lint: ## Format check + shellcheck + bash -n (read-only)
	shfmt -d $(SH)
	shellcheck $(SH)
	@for f in $(SH); do bash -n $$f || exit 1; done

typecheck: ## n/a
	@echo "typecheck: n/a"

test: ## n/a (lint is the bar)
	@echo "test: n/a"

check: lint typecheck test ## Done gate

build: ## n/a
	@echo "build: n/a"

clean: ## n/a
	@echo "clean: n/a"
