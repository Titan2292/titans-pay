# Titans-Pay Project Index

Complete file and directory reference for the polyglot payment processing platform.

## 📋 Documentation (Read These First)

| File | Purpose | Audience |
|------|---------|----------|
| [`SETUP_SUMMARY.md`](SETUP_SUMMARY.md) | Complete overview of the project | Everyone - Start here! |
| [`QUICKSTART.md`](QUICKSTART.md) | 5-minute setup guide | Developers |
| [`README.md`](README.md) | Main project documentation | Everyone |
| [`POLYGLOT_SETUP.md`](POLYGLOT_SETUP.md) | Detailed technical setup | Advanced users |
| [`PROJECT_INDEX.md`](PROJECT_INDEX.md) | This file - file reference | Navigation |

## 🔧 Configuration Files

### Build & Package Management
- **[`Cargo.toml`](Cargo.toml)** - Rust package manifest
  - Dependencies: serde, tokio, reqwest, chrono
  - Edition: 2021
  
- **[`package.json`](package.json)** - Node.js/npm configuration
  - Scripts: build, dev, test, lint, type-check
  - Dependencies: axios, dotenv, typescript, jest, eslint

- **[`pyproject.toml`](pyproject.toml)** - Python project configuration
  - Build system: setuptools + wheel
  - Dependencies: pydantic, sqlalchemy, requests
  - Dev tools: pytest, mypy, black, flake8

### Development Tools
- **[`tsconfig.json`](tsconfig.json)** - TypeScript compiler options
  - Target: ES2020
  - Strict mode: Enabled
  - Module: CommonJS

- **[`jest.config.js`](jest.config.js)** - Jest test framework configuration
  - Preset: ts-jest
  - Test environment: node
  - Coverage: Enabled

- **[`.eslintrc.json`](.eslintrc.json)** - ESLint linting rules
  - Parser: @typescript-eslint
  - Extends: recommended rules
  - Rules: Semicolons, quotes, indentation

- **[`Makefile`](Makefile)** - Build automation
  - Targets: install, build, test, lint, fmt, clean, dev
  - Multi-language support

### Environment & Git
- **[`.env.example`](.env.example)** - Environment variables template
  - API configuration
  - Payment defaults
  - Database settings
  
- **[`.gitignore`](.gitignore)** - Git ignore patterns
  - Rust: target/, Cargo.lock
  - Node: node_modules/, dist/
  - Python: __pycache__/, .pytest_cache/
  - IDE: .vscode/, .idea/

## 🚀 Source Code

### Rust (`src/`)
Core performance-critical payment processing code.

- **[`src/lib.rs`](src/lib.rs)** - Rust library entry point
  - Module declarations
  - Public exports
  - Integration tests
  
- **[`src/processor.rs`](src/processor.rs)** - Payment processor module
  - `PaymentProcessor` struct: transaction handling
  - `PaymentResult` struct: processing results
  - Methods: process(), validate(), get_status()
  
- **[`src/validator.rs`](src/validator.rs)** - Transaction validator
  - Validation functions for amounts, currencies
  - Fraud detection patterns
  - Compliance checking
  - Unit tests included

### TypeScript (`src/ts/`)
Type-safe application logic and service layer.

- **[`src/ts/index.ts`](src/ts/index.ts)** - Main application entry
  - `Titans-Pay` main class
  - Type definitions: `Transaction`, `PaymentResult`
  - Public API: processPayment(), validateTransaction()
  - Exports: Classes and types

- **[`src/ts/services/PaymentService.ts`](src/ts/services/PaymentService.ts)** - Payment processing service
  - `PaymentService` class
  - Methods:
    - `processPayment()`: Process payment transactions
    - `validateTransaction()`: Validate payment data
    - `getTransactionStatus()`: Get payment status
    - `cancelPayment()`: Cancel transaction
  - HTTP client: Axios
  - Error handling: Try/catch

- **[`src/ts/services/TransactionProcessor.ts`](src/ts/services/TransactionProcessor.ts)** - Transaction processing
  - `TransactionProcessor` class
  - Methods:
    - `handleTransaction()`: Process transaction
    - `cancelTransaction()`: Cancel transaction
    - `getHistory()`: Get transaction history
  - Error handling and logging

### JavaScript (`src/js/`)
Lightweight utilities and browser-compatible helpers.

- **[`src/js/utils.js`](src/js/utils.js)** - Utility functions
  - `formatCurrency()`: Format amounts as currency
  - `calculateFee()`: Calculate transaction fees
  - `validateAmount()`: Validate payment amounts
  - `parseTransactionDate()`: Parse transaction dates
  - `isValidCurrency()`: Currency validation
  - CommonJS exports

### Python (`src/python/`)
Financial computing and payment processing.

- **[`src/python/__init__.py`](src/python/__init__.py)** - Package initialization
  - Version: 0.1.0
  - Exports: PaymentProcessor, TransactionValidator

- **[`src/python/processor.py`](src/python/processor.py)** - Payment processor
  - `PaymentProcessor` class:
    - `__init__()`: Initialize processor
    - `process_payment()`: Process transactions
    - `get_transaction_history()`: Get history
    - `cancel_payment()`: Cancel transaction
  - Pydantic validation
  - Database ORM support

- **[`src/python/validator.py`](src/python/validator.py)** - Validator module
  - `TransactionValidator` static methods:
    - `validate_amount()`: Validate amounts
    - `validate_currency()`: Validate currencies
    - `check_fraud()`: Fraud detection
    - `validate_payment_method()`: Payment method validation
  - Type hints and dataclass structures

## 🧪 Tests

### TypeScript/Jest Tests
- **[`tests/ts/index.test.ts`](tests/ts/index.test.ts)**
  - Titans-Pay class tests
  - PaymentService tests
  - TransactionProcessor tests
  - Error handling tests
  - Integration tests

### Python/Pytest Tests
- **[`tests/py/test_processor.py`](tests/py/test_processor.py)**
  - PaymentProcessor initialization
  - Payment processing logic
  - Transaction history retrieval
  - Error handling

- **[`tests/py/test_validator.py`](tests/py/test_validator.py)**
  - Amount validation tests
  - Currency validation tests
  - Fraud detection tests
  - Edge case testing

### Rust Tests
- Inline in source files (`src/processor.rs`, `src/validator.rs`)
- Run with: `cargo test`

## 🔄 CI/CD

- **[`.github/workflows/ci.yml`](.github/workflows/ci.yml)** - GitHub Actions workflow
  - Test on Node.js 18.x, 20.x
  - Test on Python 3.9, 3.10, 3.11
  - Test on Rust stable
  - Linting and type checking
  - Code formatting checks
  - Coverage reports

## 📊 File Statistics

| Category | Count |
|----------|-------|
| Configuration Files | 8 |
| Documentation | 5 |
| Rust Source | 3 |
| TypeScript Source | 3 |
| JavaScript Source | 1 |
| Python Source | 3 |
| Test Files | 3 |
| **Total** | **29** |

## 🗂️ Directory Tree

```
titans-pay/
├── 📄 Documentation
│   ├── README.md                    # Main documentation
│   ├── QUICKSTART.md               # 5-minute setup
│   ├── POLYGLOT_SETUP.md           # Detailed guide
│   ├── SETUP_SUMMARY.md            # Project overview
│   └── PROJECT_INDEX.md            # This file
│
├── ⚙️ Configuration
│   ├── Cargo.toml                  # Rust config
│   ├── package.json                # Node.js config
│   ├── pyproject.toml              # Python config
│   ├── tsconfig.json               # TypeScript config
│   ├── jest.config.js              # Jest config
│   ├── .eslintrc.json              # ESLint config
│   ├── .env.example                # Env template
│   ├── .gitignore                  # Git ignore
│   └── Makefile                    # Build automation
│
├── 🚀 Source Code (src/)
│   ├── lib.rs                      # Rust entry
│   ├── processor.rs                # Rust processor
│   ├── validator.rs                # Rust validator
│   ├── ts/                         # TypeScript
│   │   ├── index.ts
│   │   └── services/
│   │       ├── PaymentService.ts
│   │       └── TransactionProcessor.ts
│   ├── js/                         # JavaScript
│   │   └── utils.js
│   └── python/                     # Python
│       ├── __init__.py
│       ├── processor.py
│       └── validator.py
│
├── 🧪 Tests (tests/)
│   ├── ts/
│   │   └── index.test.ts
│   └── py/
│       ├── test_processor.py
│       └── test_validator.py
│
├── 🔄 CI/CD (.github/)
│   └── workflows/
│       └── ci.yml
│
└── 📋 Project files
    └── .git/                       # Git repository
```

## 🚀 Quick Reference

### Installation
```bash
make install      # Install all dependencies
```

### Building
```bash
make build        # Build all
npm run build:ts  # Build TypeScript
cargo build --release  # Build Rust
```

### Testing
```bash
make test         # Test all
npm test          # Jest
pytest tests/py/  # Pytest
cargo test        # Rust
```

### Code Quality
```bash
make check-all    # All checks
make fmt          # Format code
npm run lint      # ESLint
cargo clippy      # Rust lint
```

## 🔗 Key Relationships

```
Application Layer
├── TypeScript (Titans-Pay)
├── JavaScript (utils)
└── Python (processor, validator)
        ↓
Service Layer
├── PaymentService (TS)
├── TransactionProcessor (TS)
└── PaymentProcessor (Python)
        ↓
Core Layer
├── Rust (high-performance)
├── Pydantic/SQLAlchemy (Python)
└── Utilities (JS)
```

## 📚 Usage Examples

### TypeScript
```typescript
import { Titans-Pay } from './src/ts/index';
const app = new Titans-Pay();
const result = await app.processPayment(transaction);
```

### Python
```python
from titans_pay.processor import PaymentProcessor
processor = PaymentProcessor()
result = processor.process_payment(transaction)
```

### JavaScript
```javascript
const utils = require('./src/js/utils.js');
const formatted = utils.formatCurrency(amount);
```

### Rust
```rust
use titans_pay::processor::PaymentProcessor;
let processor = PaymentProcessor::new();
let result = processor.process(transaction);
```

## ✅ Getting Started

1. **Read**: Start with [`SETUP_SUMMARY.md`](SETUP_SUMMARY.md)
2. **Quick Setup**: Follow [`QUICKSTART.md`](QUICKSTART.md)
3. **Install**: Run `make install`
4. **Build**: Run `make build`
5. **Test**: Run `make test`
6. **Code**: Start developing!

## 🤝 Contributing

- Follow the structure of existing code
- Write tests for new features
- Run `make check-all` before committing
- Update documentation as needed

## 📞 Support

- Check [`POLYGLOT_SETUP.md`](POLYGLOT_SETUP.md) for troubleshooting
- Review test files for usage examples
- Read inline code documentation

---

**Project**: Titans-Pay  
**Version**: 0.1.0  
**Status**: Ready for Development  
**Type**: Polyglot Payment Processing Platform
