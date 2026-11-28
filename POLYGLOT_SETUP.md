# Titans-Pay Polyglot Setup Guide

This document provides an overview of the polyglot architecture combining Rust, TypeScript, JavaScript, and Python for payment processing.

## Architecture Overview

```
┌─────────────────────────────────────────────────┐
│                   Titans-Pay                    │
├─────────────────────────────────────────────────┤
│                                                 │
│  ┌────────────────┐  ┌──────────────┐  ┌──────┐ │
│  │  TypeScript    │  │  JavaScript  │  │Python│ │
│  │  (Services)    │  │  (Utilities) │  │(Core)│ │
│  └────────────────┘  └──────────────┘  └──────┘ │
│          │                   │               │   │
│          └───────────────────┼───────────────┘   │
│                              │                   │
│                    ┌─────────▼──────────┐        │
│                    │  Rust Backend      │        │
│                    │  (Performance)     │        │
│                    └────────────────────┘        │
│                                                 │
└─────────────────────────────────────────────────┘
```

## Component Breakdown

### 🦀 Rust (`src/lib.rs`)
- **Purpose**: Core performance-critical payment processing
- **Use Cases**:
  - High-speed transaction validation
  - Encryption and cryptography
  - Real-time fraud detection
  - System integration with native code

**Key Features**:
- Cargo.toml: Rust project manifest
- src/lib.rs: Main library entry point
- src/processor.rs: Payment processor module
- src/validator.rs: Transaction validation

**Commands**:
```bash
cargo build --release          # Build optimized binary
cargo test                     # Run Rust tests
cargo fmt                      # Format code
cargo clippy                   # Lint code
```

### 📘 TypeScript (`src/ts/`)
- **Purpose**: Type-safe service layer and business logic
- **Use Cases**:
  - Payment API services
  - Transaction management
  - Data transformation
  - Backend services

**Key Files**:
- package.json: Node.js project manifest
- tsconfig.json: TypeScript configuration
- src/ts/index.ts: Main application entry
- src/ts/services/: Service classes
  - PaymentService.ts: Payment processing service
  - TransactionProcessor.ts: Transaction handling

**Commands**:
```bash
npm run build:ts              # Compile TypeScript
npm run dev                   # Run in development
npm test                      # Run tests
npm run type-check            # Type checking
npm run lint                  # Run ESLint
```

### 🟡 JavaScript (`src/js/`)
- **Purpose**: Lightweight utilities and browser compatibility
- **Use Cases**:
  - Utility functions
  - Browser-side calculations
  - Lightweight helper scripts
  - Cross-platform utilities

**Key Files**:
- src/js/utils.js: Utility functions
  - Currency conversion
  - Amount formatting
  - Date/time utilities
  - Validation helpers

**Functions**:
- `formatCurrency()`: Format amounts as currency
- `calculateFee()`: Calculate transaction fees
- `validateAmount()`: Validate payment amounts
- `parseTransactionDate()`: Parse transaction dates

### 🐍 Python (`src/python/`)
- **Purpose**: Payment processing and validation
- **Use Cases**:
  - Transaction validation
  - Fraud detection
  - Data analysis and reporting
  - Financial calculations

**Key Files**:
- pyproject.toml: Python project configuration
- src/python/__init__.py: Package initialization
- src/python/processor.py: Payment processor
- src/python/validator.py: Transaction validator

**Key Classes**:
- `PaymentProcessor`: Handle payment transactions
- `TransactionValidator`: Validate transactions
- `FraudDetector`: Detect fraudulent transactions

**Commands**:
```bash
pip install -e ".[dev]"       # Install with dev dependencies
python -m pytest              # Run tests
python -m mypy                # Type checking
python -m black               # Format code
python -m flake8              # Lint code
```

## Development Workflow

### 1. Local Setup
```bash
# Install all dependencies
make install

# Or manually:
npm install                   # Node.js dependencies
pip install -e ".[dev]"       # Python development
cargo fetch                   # Rust dependencies
```

### 2. Building
```bash
# Build all components
make build

# Or individually:
npm run build:ts              # TypeScript
cargo build --release         # Rust
# Python doesn't need compilation
```

### 3. Testing
```bash
# Run all tests
make test

# Or individually:
npm test                      # TypeScript/Jest tests
python -m pytest tests/py/    # Python tests
cargo test                    # Rust tests
```

### 4. Code Quality
```bash
# Full check
make check-all

# Individual checks:
npm run lint                  # TypeScript linting
python -m mypy                # Python type checking
cargo clippy                  # Rust linting

# Format code
make fmt
```

## Inter-Language Communication

### TypeScript ↔ Python
Use `child_process` or external APIs:
```typescript
import { exec } from 'child_process';

exec('python src/python/process.py', (error, stdout) => {
  // Handle Python output
});
```

### TypeScript ↔ Rust
Use WASM or FFI bindings (future implementation):
```typescript
// Will support direct Rust function calls via WebAssembly
```

### JavaScript ↔ Others
JavaScript can be executed in Node.js environment:
```javascript
const utils = require('./src/js/utils.js');
const fee = utils.calculateFee(amount, percent);
```

## Project Structure Best Practices

```
src/
├── lib.rs                 # Rust entry point
├── processor.rs           # Rust modules
├── validator.rs
├── ts/                    # TypeScript source
│   ├── index.ts
│   ├── services/
│   ├── types/
│   └── utils/
├── js/                    # JavaScript utilities
│   ├── utils.js
│   └── helpers.js
└── python/                # Python source
    ├── __init__.py
    ├── processor.py
    ├── validator.py
    ├── fraud/
    └── utils/

tests/
├── ts/                    # TypeScript tests
├── py/                    # Python tests
└── rust/                  # Rust tests (in src/)
```

## CI/CD Pipeline

GitHub Actions workflow (`.github/workflows/ci.yml`):
- Tests run on push and PR
- Matrix testing for multiple versions:
  - Node.js: 18.x, 20.x
  - Python: 3.9, 3.10, 3.11
  - Rust: stable
- All linters and type checkers run
- Coverage reports generated

## Performance Considerations

1. **Rust**: Use for CPU-intensive operations
   - Payment processing algorithms
   - Encryption/decryption
   - Fraud detection patterns
   - Batch processing

2. **TypeScript**: Use for logic and orchestration
   - API services
   - Data transformation
   - Business logic
   - Request handling

3. **JavaScript**: Use for lightweight utilities
   - Frontend code
   - Browser compatibility
   - Simple calculations
   - Helper functions

4. **Python**: Use for data processing
   - Validation logic
   - Fraud analysis
   - Reporting
   - Financial calculations

## Dependency Management

### Rust Dependencies
- `serde`: Serialization/deserialization
- `tokio`: Async runtime
- `chrono`: Date/time handling

### Node.js Dependencies
- `axios`: HTTP client
- `typescript`: Type safety
- `jest`: Testing framework
- `eslint`: Code linting

### Python Dependencies
- `pydantic`: Data validation
- `sqlalchemy`: Database ORM
- `requests`: HTTP client
- `pytest`: Testing framework

## Troubleshooting

### Module Import Errors
Ensure `PYTHONPATH` includes `src/python`:
```bash
export PYTHONPATH="${PYTHONPATH}:./src/python"
```

### Build Failures
1. Check Rust version: `rustc --version`
2. Update Node.js: `node --version`
3. Update Python: `python --version`
4. Reinstall dependencies: `make clean && make install`

### Test Failures
- Run individual test suites to isolate issues
- Check compatibility versions in CI workflow
- Review test logs for specific errors

## Future Enhancements

1. **WASM Integration**: Compile Rust to WebAssembly for browser use
2. **REST API**: Create unified API across all languages
3. **Docker**: Multi-container setup for all components
4. **Package Distribution**: Publish to npm, PyPI, and crates.io
5. **Documentation**: Auto-generated from code docs
6. **Performance Monitoring**: Benchmarking suite
