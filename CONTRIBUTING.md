# 🤝 Contributing to DesignPulse-CLI

Thank you for your interest in contributing to DesignPulse-CLI! This guide will help you get started.

## 📋 Development Setup

### Prerequisites
- Python 3.8 or higher
- No external dependencies required (zero-dependency project)

### Setup
```bash
git clone https://github.com/gitstq/DesignPulse-CLI.git
cd DesignPulse-CLI
python -m designpulse.cli version  # Verify installation
```

### Running Tests
```bash
python -m unittest tests.test_designpulse -v
```

## 🏗️ Project Structure

```
DesignPulse-CLI/
├── designpulse/
│   ├── __init__.py          # Package metadata
│   ├── cli.py               # Command-line interface
│   ├── core/
│   │   ├── analyzer.py      # Aesthetics analysis engine
│   │   ├── exporter.py      # Report export (MD/JSON/HTML/Terminal)
│   │   └── tui.py           # Terminal UI components
│   └── styles/
│       └── presets.py       # Design style templates
├── tests/
│   └── test_designpulse.py  # Unit & integration tests
├── setup.py
├── pyproject.toml
└── README.md
```

## 📝 Commit Convention

We follow the Angular commit convention:

- `feat: new feature`
- `fix: bug fix`
- `docs: documentation update`
- `refactor: code refactoring`
- `test: test addition/modification`
- `chore: maintenance task`

## 🐛 Reporting Issues

When filing an issue, please include:
1. **OS and Python version**
2. **Command that caused the issue**
3. **Expected vs actual behavior**
4. **Sample code that reproduces the issue** (if applicable)

## 💡 Feature Requests

We welcome ideas for:
- New design style presets
- Additional anti-pattern detection rules
- New output formats
- Framework-specific analysis rules (React, Vue, etc.)

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.
