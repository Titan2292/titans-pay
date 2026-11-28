# Titans-Pay

A polyglot payment processing platform combining **Rust**, **TypeScript**, **JavaScript**, and **Python** to provide comprehensive transaction processing, validation, and reporting capabilities.

## Project Structure

```
titans-pay/
├── src/
│   ├── rust/              # Rust backend for performance-critical tasks
│   │   └── lib.rs
│   ├── ts/                # TypeScript source files
│   │   ├── index.ts
│   │   ├── services/
│   │   └── types/
│   ├── js/                # JavaScript utilities and scripts
│   │   └── utils.js
│   └── python/            # Python payment processing
│       ├── __init__.py
│       ├── processor/
│       └── validator/
├── tests/
│   ├── rust/
│   ├── ts/
│   └── py/
├── Cargo.toml             # Rust manifest
├── package.json           # Node.js manifest
├── pyproject.toml         # Python project config
├── tsconfig.json          # TypeScript configuration
├── jest.config.js         # Jest test runner config
└── .eslintrc.json         # ESLint configuration
```

## Languages & Purpose

### Rust 🦀
- High-performance transaction processing
- FFI (Foreign Function Interface) for other languages
- Real-time payment validation
- Build with: `cargo build --release`

### TypeScript
- Main application logic
- Payment service layer
- Type-safe transaction handling
- Build with: `npm run build:ts`

### JavaScript
- Utility functions
- Browser compatibility layer
- Payment calculation scripts
- Run with: `node src/js/*.js`

### Python 🐍
- Payment validation and processing
- Data analysis and reporting
- Financial calculations
- Run tests with: `python -m pytest tests/py/`

## Setup

### Prerequisites
- Rust 1.70+ ([install](https://rustup.rs/))
- Node.js 18+ ([install](https://nodejs.org/))
- Python 3.9+ ([install](https://www.python.org/))

### Installation

1. **Install dependencies**
   ```bash
   # Node.js dependencies
   npm install
   
   # Python dependencies (optional, for Python components)
   pip install -e ".[dev]"
   ```

2. **Build the project**
   ```bash
   npm run build
   ```

## Development

### TypeScript/JavaScript Development
```bash
# Type checking
npm run type-check

# Run linter
npm run lint

# Run tests
npm test

# Development mode
npm run dev
```

### Rust Development
```bash
# Build debug version
cargo build

# Build release version
cargo build --release

# Run tests
cargo test

# Format code
cargo fmt

# Check code
cargo clippy
```

### Python Development
```bash
# Run Python tests
python -m pytest tests/py/ -v

# Format Python code
black titans_pay/

# Type check
mypy titans_pay/

# Lint
flake8 titans_pay/
```

## API Integration

### TypeScript/JavaScript
```typescript
import { PaymentProcessor } from './services/PaymentProcessor';

const processor = new PaymentProcessor();
const result = await processor.processPayment(transactionData);
```

### Python
```python
from titans_pay.processor import PaymentProcessor

processor = PaymentProcessor()
result = processor.process_payment(transaction_data)
```

### Rust
```rust
use titans_pay::processor::PaymentProcessor;

let processor = PaymentProcessor::new();
let result = processor.process_payment(transaction);
```

## Testing

```bash
# Run all tests
npm test

# Run TypeScript tests
npm test -- tests/ts/

# Run Python tests
python -m pytest tests/py/ -v

# Run Rust tests
cargo test

# Generate coverage
npm test -- --coverage
```

## Contributing

1. Create a feature branch
2. Make changes following the style guide for each language
3. Write tests for new functionality
4. Submit a pull request

## License

MIT License - see LICENSE file for details

## Resources

- [Rust Documentation](https://doc.rust-lang.org/)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)
- [MDN Web Docs](https://developer.mozilla.org/)
- [Python Documentation](https://docs.python.org/)
