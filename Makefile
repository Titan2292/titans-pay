.PHONY: help install build test clean lint fmt check-all

help:
	@echo "SkyMoonScope - Polyglot Astronomy Project"
	@echo ""
	@echo "Available commands:"
	@echo "  make install      - Install all dependencies"
	@echo "  make build        - Build all components"
	@echo "  make test         - Run all tests"
	@echo "  make test-ts      - Run TypeScript tests"
	@echo "  make test-py      - Run Python tests"
	@echo "  make test-rust    - Run Rust tests"
	@echo "  make lint         - Run all linters"
	@echo "  make fmt          - Format all code"
	@echo "  make check-all    - Run all checks"
	@echo "  make clean        - Clean build artifacts"
	@echo "  make dev          - Start development server"

install:
	npm install
	pip install -e ".[dev]"
	cargo fetch

build:
	npm run build
	cargo build --release

build-ts:
	npm run build:ts

build-rust:
	cargo build --release

test:
	npm test
	python -m pytest tests/py/ -v
	cargo test

test-ts:
	npm test

test-py:
	python -m pytest tests/py/ -v

test-rust:
	cargo test

lint:
	npm run lint
	python -m flake8 src/python tests/py
	cargo clippy -- -D warnings

fmt:
	npm run fmt || npx prettier --write "src/**/*.ts"
	black skymoonscope/ tests/
	cargo fmt

type-check:
	npm run type-check
	python -m mypy src/python

check-all: type-check lint test

clean:
	rm -rf node_modules dist target build *.egg-info
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	cargo clean

dev:
	npm run dev

.DEFAULT_GOAL := help
