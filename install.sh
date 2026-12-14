#!/usr/bin/env bash
# BIP-39 Seed Forge — one-line installer
# Usage:
#   curl -fsSL https://raw.githubusercontent.com/drickkamande-tech/bip39-seed-forge/main/install.sh | bash
# Or:
#   bash install.sh

set -e

REPO="https://github.com/drickkamande-tech/bip39-seed-forge.git"
DIR="${HOME}/.local/share/bip39-seed-forge"

GREEN='\033[0;32m'
CYAN='\033[0;36m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${CYAN}╔════════════════════════════════════════════════════╗${NC}"
echo -e "${CYAN}║   BIP-39 Seed Forge — Installer                    ║${NC}"
echo -e "${CYAN}╚════════════════════════════════════════════════════╝${NC}"
echo ""

# Check Python
if ! command -v python3 >/dev/null 2>&1; then
    echo -e "${RED}[!] python3 not found. Please install Python 3.8+ first.${NC}"
    exit 1
fi

PY_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info[0]}.{sys.version_info[1]}")')
echo -e "${GREEN}[✓]${NC} Python ${PY_VERSION} detected"

# Check pip
if ! command -v pip3 >/dev/null 2>&1 && ! python3 -m pip --version >/dev/null 2>&1; then
    echo -e "${RED}[!] pip not found. Please install pip first.${NC}"
    exit 1
fi
echo -e "${GREEN}[✓]${NC} pip available"

# Clone or update
if [ -d "${DIR}" ]; then
    echo -e "${YELLOW}[*]${NC} Existing installation found. Updating..."
    (cd "${DIR}" && git pull --quiet) || {
        echo -e "${YELLOW}[*]${NC} git pull failed; re-cloning..."
        rm -rf "${DIR}"
        git clone --quiet "${REPO}" "${DIR}"
    }
else
    echo -e "${YELLOW}[*]${NC} Cloning repository..."
    mkdir -p "$(dirname "${DIR}")"
    git clone --quiet "${REPO}" "${DIR}"
fi

# Install editable
echo -e "${YELLOW}[*]${NC} Installing..."
(cd "${DIR}" && python3 -m pip install --quiet -e .)

# Verify
if command -v bip39-forge >/dev/null 2>&1; then
    VERSION=$(bip39-forge --version)
    echo -e "${GREEN}[✓]${NC} ${VERSION} installed"
    echo ""
    echo -e "${CYAN}════════════════════════════════════════════════════${NC}"
    echo -e "${GREEN}  Installation complete!${NC}"
    echo -e "${CYAN}════════════════════════════════════════════════════${NC}"
    echo ""
    echo "  Try it now:"
    echo ""
    echo -e "    ${YELLOW}bip39-forge start${NC}"
    echo ""
    echo "  Documentation:"
    echo ""
    echo -e "    ${CYAN}https://github.com/drickkamande-tech/bip39-seed-forge${NC}"
    echo ""
else
    echo -e "${RED}[!] Installation succeeded but command not found.${NC}"
    echo "    Check your PATH or run: python3 -m bip39_forge"
    exit 1
fi
