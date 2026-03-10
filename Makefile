PYTHON ?= python3
VENV   := .venv
BIN    := $(VENV)/bin

.DEFAULT_GOAL := help

# ── Help ─────────────────────────────────────────────────────────────────────

.PHONY: help
help: ## Show this help
	@echo ""
	@echo "markdowns-concatenation — Makefile"
	@echo ""
	@echo "Usage:"
	@echo "  make \033[36m<target>\033[0m"
	@echo ""
	@echo "Targets:"
	@awk -F ':.*##' '/^[a-zA-Z_-]+:.*##/ { printf "  \033[36m%-16s\033[0m %s\n", $$1, $$2 }' $(MAKEFILE_LIST)
	@echo ""

# ── Environment / Install ────────────────────────────────────────────────────

.PHONY: venv
venv: ## Create virtual environment
	$(PYTHON) -m venv $(VENV)
	$(BIN)/pip install --upgrade pip

.PHONY: install
install: venv ## Install package + deps (uses pdf-markdown from git)
	$(BIN)/pip install -e .

.PHONY: install-dev
install-dev: venv ## Install package + dev deps (pytest, ruff)
	$(BIN)/pip install -e ".[dev]"

# ── Format / Lint ──────────────────────────────────────────────────────────────

.PHONY: format
format: ## Format code with ruff
	$(BIN)/ruff format markdowns_concatenation/ tests/ scripts/

.PHONY: lint
lint: ## Lint with ruff
	$(BIN)/ruff check markdowns_concatenation/ tests/ scripts/

.PHONY: lint-fix
lint-fix: ## Lint and auto-fix safe issues
	$(BIN)/ruff check --fix markdowns_concatenation/ tests/ scripts/

.PHONY: check
check: format lint ## Format then lint (quality gate)

# ── Tests ──────────────────────────────────────────────────────────────────────

.PHONY: test
test: ## Run pytest
	$(BIN)/pytest

.PHONY: test-cov
test-cov: ## Run pytest with coverage report
	$(BIN)/pytest --cov=markdowns_concatenation --cov-report=term-missing

# ── Test data ─────────────────────────────────────────────────────────────────

.PHONY: generate-shakespeare
generate-shakespeare: ## Generate placeholder Shakespeare PDFs (COUNT=N, TEST_DATA_DIR from .env)
	$(BIN)/python scripts/generate_shakespeare_pdfs.py \
		$(if $(COUNT),--count $(COUNT),)

.PHONY: download-shakespeare
download-shakespeare: ## Download full Shakespeare PDFs from Folger (COUNT=N, TEST_DATA_DIR from .env)
	$(BIN)/python scripts/download_shakespeare_folger.py \
		$(if $(COUNT),--count $(COUNT),)

# ── Validation (via pdf-markdown) ──────────────────────────────────────────────

.PHONY: validate
validate: ## Validate markdown output (pass OUTPUT=<dir> or OUTPUT=<file>)
	$(BIN)/pdf-markdown validate --output $(or $(OUTPUT), ../transformed)

.PHONY: validate-strict
validate-strict: ## Validate markdown output, fail on missing images
	$(BIN)/pdf-markdown validate --output $(or $(OUTPUT), ../transformed) --strict

# ── Concatenation ─────────────────────────────────────────────────────────────

.PHONY: concatenate
concatenate: ## Concatenate .md files from INPUT= to OUTPUT= (LIMIT=N, TEST_DATA_FILE_LIMIT from .env)
	$(BIN)/python scripts/concatenate_markdowns.py \
		--input $(or $(INPUT), ../transformed/shakespeare) \
		--output $(or $(OUTPUT), combined.md) \
		$(if $(LIMIT),--limit $(LIMIT),) \
		$(if $(MERGE_METADATA),--merge-metadata,) \
		$(if $(NO_METADATA),--no-metadata,)

# ── Build ─────────────────────────────────────────────────────────────────────

.PHONY: build
build: ## Build wheel and sdist
	$(BIN)/pip install build -q
	$(BIN)/python -m build

# ── Housekeeping ──────────────────────────────────────────────────────────────

.PHONY: clean
clean: ## Remove build artefacts and caches
	rm -rf dist/ build/ *.egg-info markdowns_concatenation/*.egg-info
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -name "*.pyc" -delete 2>/dev/null || true
	find . -name ".coverage" -delete 2>/dev/null || true

.PHONY: clean-all
clean-all: clean ## Remove build artefacts and virtual environment
	rm -rf $(VENV)
