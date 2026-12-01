# Contributing to Titans-Pay

Thank you for your interest in contributing to **Titans-Pay**! We are excited to have you as part of our community.

Titans-Pay is a polyglot payment processing platform combining Rust, TypeScript, JavaScript, and Python. We value collaboration, clean code, and comprehensive testing across all languages.

## 🚀 Getting Started

### Prerequisites
- Rust 1.70+ with `cargo`
- Node.js 18+ with `npm`
- Python 3.9+ with `pip`
- Git

### Development Setup

```bash
# Clone the repository
git clone https://github.com/Titan2292/titans-pay.git
cd titans-pay

# Install all dependencies
make install

# Build the project
make build

# Run tests
make test
```

## 📚 Development Guide

### Code Standards by Language

#### Rust
- Follow `cargo fmt` and `cargo clippy` guidelines
- Include doc comments for public APIs
- Run: `cargo test` to verify changes

#### TypeScript/JavaScript
- Use ESLint: `npm run lint`
- Format with Prettier: `npm run fmt`
- Write Jest tests for new functionality
- Run: `npm test`

#### Python
- Follow Black formatting: `black titans_pay/`
- Use type hints (mypy compatible)
- Run: `python -m pytest tests/py/ -v`
- Flake8 linting: `python -m flake8 src/python`

### Making Changes

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Update relevant files for your feature
   - Add tests (required for all new features)
   - Update documentation if needed

3. **Run all checks before committing**
   ```bash
   make check-all  # Runs lint, type-check, and test
   ```

4. **Commit with clear messages**
   ```bash
   git add .
   git commit -m "feat: add new payment validator
   
   - Add validation logic for transaction types
   - Include unit tests for all scenarios
   - Update documentation"
   ```

5. **Push and create a Pull Request**
   ```bash
   git push origin feature/your-feature-name
   ```

## 🧪 Testing Requirements

- **New features**: Must include tests in appropriate language(s)
- **Bug fixes**: Include a test that reproduces the issue
- **All tests must pass**: Run `make test` before submitting PR
- **Coverage**: Aim for >80% test coverage

## 📋 Pull Request Process

1. Ensure all tests pass: `make test`
2. Ensure linting passes: `make lint`
3. Update README.md if behavior changes
4. Add yourself to the CONTRIBUTORS file
5. Create PR with clear description of changes
6. Address review comments promptly

## 🐛 Reporting Issues

- Use GitHub Issues for bug reports
- Provide minimal reproducible example
- Include language/environment details
- Specify expected vs. actual behavior

## 📝 Documentation

- Update README.md for user-facing changes
- Add code comments for complex logic
- Update this file if processes change
- Provide examples for new APIs

## 🎯 Code Review Checklist

Before submitting a PR, verify:
- [ ] Code follows language-specific standards
- [ ] Tests are included and passing
- [ ] No breaking changes without discussion
- [ ] Documentation updated
- [ ] Commit messages are clear
- [ ] No debugging code left in
- [ ] Performance impact considered

## 💬 Questions?

Feel free to:
- Open a GitHub Issue for questions
- Join our discussions
- Contact the maintainers

Let's build a robust, polyglot payment processing platform together! 🚀