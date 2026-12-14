# 🤝 Contributing to BIP-39 Seed Forge

First off — **thank you** for considering contributing! This project thrives on community input.

---

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Ways to Contribute](#ways-to-contribute)
- [Development Setup](#development-setup)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Commit Messages](#commit-messages)
- [Pull Request Process](#pull-request-process)
- [Reporting Bugs](#reporting-bugs)
- [Requesting Features](#requesting-features)

---

## Code of Conduct

This project follows the [Contributor Covenant](https://www.contributor-covenant.org/version/2/1/code_of_conduct/). By participating, you agree to uphold a welcoming, harassment-free environment.

**TL;DR:** Be kind. Be respectful. Assume good intent.

---

## Ways to Contribute

| Type | How |
|------|-----|
| 🐛 **Bug reports** | [Open an issue](https://github.com/drickkamande-tech/bip39-seed-forge/issues/new?template=bug_report.md) |
| ✨ **Feature requests** | [Open an issue](https://github.com/drickkamande-tech/bip39-seed-forge/issues/new?template=feature_request.md) |
| 💻 **Code** | Fork → branch → PR |
| 📚 **Documentation** | Fix typos, add examples, clarify |
| 🧪 **Tests** | Add coverage |
| 🌍 **Translations** | Add wordlists (ES, JP, KR, FR, IT, CZ, PT) |
| ⭐ **Stars** | Star the repo — helps visibility |

---

## Development Setup

```bash
# 1. Fork the repository on GitHub, then:

# 2. Clone your fork
git clone https://github.com/drickkamande-tech/bip39-seed-forge.git
cd bip39-seed-forge

# 3. Add the upstream remote
git remote add upstream https://github.com/ORIGINAL/bip39-seed-forge.git

# 4. Install in editable mode
pip install -e .

# 5. Install test deps
pip install pytest

# 6. Verify everything works
bip39-forge start
python3 -m pytest tests/ -v
