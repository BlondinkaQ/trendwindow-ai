.PHONY: install lint format typecheck test check

install:
	pip install -e ".[dev]"
	pre-commit install

lint:
	ruff check src tests .github/scripts
	ruff format --check src tests .github/scripts

format:
	ruff check --fix src tests .github/scripts
	ruff format src tests .github/scripts

typecheck:
	mypy src tests

test:
	pytest

check: lint typecheck test
