# Titans-Pay Quick Start Guide

Get up and running with the polyglot payment processing platform in minutes.

## Prerequisites

- **Rust**: 1.70+ ([Install](https://rustup.rs/))
- **Node.js**: 18+ ([Install](https://nodejs.org/))
- **Python**: 3.9+ ([Install](https://www.python.org/))
- **Git**: For cloning and version control

## 5-Minute Setup

### 1. Install Dependencies
```bash
cd titans-pay

# Option A: Using Make (Linux/macOS)
make install

# Option B: Manual installation
npm install
pip install -e ".[dev]"
cargo fetch
```

### 2. Build the Project
```bash
# Build everything
make build

# Or build individually:
npm run build:ts    # TypeScript
cargo build --release  # Rust
# Python doesn't need building
```

### 3. Run Tests
```bash
# Run all tests
make test

# Or specific tests:
npm test            # TypeScript/Jest
python -m pytest tests/py/ -v  # Python
cargo test          # Rust
```

## Project Structure Quick Reference

```
├── Cargo.toml              # Rust manifest
├── package.json            # Node.js manifest
├── pyproject.toml          # Python manifest
├── Makefile                # Build automation
├── src/
│   ├── lib.rs              # Rust library entry
│   ├── processor.rs        # Rust modules
│   ├── ts/                 # TypeScript source
│   │   ├── index.ts        # Main app
│   │   └── services/       # Services
│   ├── js/                 # JavaScript utilities
│   │   └── utils.js
│   └── python/             # Python source
│       ├── processor.py
│       └── validator.py
└── tests/                  # All tests
    ├── ts/
    ├── py/
    └── (Rust in src/)
```

## Common Tasks

### TypeScript Development
```bash
# Type check
npm run type-check

# Lint
npm run lint

# Run in development
npm run dev

# Build
npm run build:ts

# Test
npm test
```

### Python Development
```bash
# Type check
python -m mypy src/python

# Lint
python -m flake8 src/python

# Format
black src/python

# Test
python -m pytest tests/py/ -v

# Install in development mode
pip install -e ".[dev]"
```

### Rust Development
```bash
# Build
cargo build --release

# Test
cargo test

# Check for issues
cargo clippy

# Format
cargo fmt

# Run
cargo run --release
```

## Running the Application

### TypeScript/Node.js
```bash
npm run dev
# or
node dist/index.js
```

### Python Scripts
```bash
python src/python/processor.py
```

### Rust Binary
```bash
cargo run --release
```

## Code Quality Checks

### Full Check Suite
```bash
make check-all
```

### Individual Checks
```bash
# TypeScript
npm run lint
npm run type-check

# Python
python -m mypy src/python
python -m flake8 src/python

# Rust
cargo clippy
cargo fmt --check
```

### Format Code
```bash
make fmt
# or
npm run fmt
black src/python
cargo fmt
```

## Testing Overview

### TypeScript/Jest
- Location: `tests/ts/`
- Run: `npm test`
- Configuration: `jest.config.js`

### Python/Pytest
- Location: `tests/py/`
- Run: `python -m pytest tests/py/ -v`
- Configuration: `pyproject.toml`

### Rust Tests
- Location: `src/` (inline tests)
- Run: `cargo test`

## Common Issues & Solutions

### "command not found: npm"
Install Node.js from https://nodejs.org/

### "command not found: python3"
Install Python from https://www.python.org/

### "error: could not compile `titans-pay`"
```bash
rustup update
cargo clean
cargo build --release
```

### "ModuleNotFoundError: No module named 'titans_pay'"
```bash
export PYTHONPATH="${PYTHONPATH}:./src/python"
# Or install in development mode:
pip install -e "."
```

### "Cannot find module '@types/jest'"
```bash
npm install
```

## Environment Configuration

Copy `.env.example` to `.env` and customize:
```bash
cp .env.example .env
# Edit .env with your settings
```

## Development Workflow

1. **Create a feature branch**
   ```bash
   git checkout -b feature/my-feature
   ```

2. **Make your changes** in the appropriate language directory

3. **Run tests**
   ```bash
   make test
   ```

4. **Run quality checks**
   ```bash
   make check-all
   ```

5. **Commit and push**
   ```bash
   git add .
   git commit -m "Add my feature"
   git push origin feature/my-feature
   ```

6. **Create a pull request**

## Documentation

- **Full Setup Guide**: See `POLYGLOT_SETUP.md`
- **API Documentation**: See `README.md`
- **Code Comments**: Inline documentation in source files

## CI/CD

GitHub Actions automatically runs:
- All tests
- Linting and formatting checks
- Type checking
- Code coverage

See `.github/workflows/ci.yml` for details.

## Next Steps

1. **Read the docs**: Check `README.md` and `POLYGLOT_SETUP.md`
2. **Explore the code**: Start with `src/ts/index.ts`
3. **Run examples**: Check the services and utilities
4. **Write code**: Create new features following the patterns
5. **Submit PR**: When ready, create a pull request

## Getting Help

- Check existing issues on GitHub
- Review inline code documentation
- Look at test files for usage examples
- Read the full setup guide in `POLYGLOT_SETUP.md`

## Success Checklist

- [ ] All dependencies installed
- [ ] `make build` completes successfully
- [ ] `make test` passes all tests
- [ ] `make check-all` shows no errors
- [ ] Environment configured (`.env`)
- [ ] Ready to start development!

Happy coding! 🚀
