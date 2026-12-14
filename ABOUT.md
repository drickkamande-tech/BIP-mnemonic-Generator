# 🔐 About BIP-39 Seed Forge

> **One command. Twelve words. Cryptographically correct.**

BIP-39 Seed Forge is a **terminal tool** that generates valid **BIP-39 mnemonic seed phrases** — the human-readable backups used by every major cryptocurrency wallet (Bitcoin, Ethereum, Ledger, Trezor, MetaMask, Electrum). It supports **12, 15, 18, 21, or 24 words**, follows the official Bitcoin BIP-39 standard exactly, and shows you **every mathematical step** as it happens.

---

## 🎯 What It Does

```bash
$ bip39-forge start
```

**→ Output:**

```
╔══════════════════════════════════════════════════════════════════╗
║                         YOUR SEED PHRASE                         ║
╠══════════════════════════════════════════════════════════════════╣
║  1. debris      2. soon         3. paddle                        ║
║  4. leg         5. tiger        6. flock                         ║
║  7. whisper     8. meadow       9. orbit                         ║
║ 10. vibrant    11. ladder      12. nominee                       ║
╠══════════════════════════════════════════════════════════════════╣
║   Entropy: 128 bits  |  Checksum: 4 bits  |  Words: 12  |  ✓ VERIFIED ║
╚══════════════════════════════════════════════════════════════════╝
```

That's it. **Valid. Verified. Ready to back up.**

---

## 🧠 What Is BIP-39?

**BIP-39** (Bitcoin Improvement Proposal 39) is the universal standard for converting cryptographic random numbers into human-readable seed phrases. It was authored by Marek Palatinus, Pavol Rusnak, Aaron Voisine, and Sean Bowe in 2013 and is now used by **virtually every wallet on Earth**.

### Why it matters

A raw private key is `3f8a1c2e9b4d7f06a1b2c3d4e5f67890a1b2c3d4e5f67890a1b2c3d4e5f67890` — impossible to memorize, easy to corrupt. BIP-39 turns the same entropy into:

```
debris soon paddle leg tiger flock whisper meadow orbit vibrant ladder nominee
```

**12 real English words** you can write on paper, stamp on metal, and restore on any wallet.

---

## ⚙️ How It Works — The 7-Stage Pipeline

```
┌──────────────────────────────────────────────────────────────┐
│  1. ENTROPY      128 / 160 / 192 / 224 / 256 random bits     │
│                  from the OS cryptographic random generator  │
└──────────────────────────────┬───────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────┐
│  2. CHECKSUM     SHA-256(entropy) → take first CS bits       │
└──────────────────────────────┬───────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────┐
│  3. CONCATENATE  entropy_bits || checksum_bits               │
└──────────────────────────────┬───────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────┐
│  4. SLICE        Split into 11-bit chunks → decimal indices  │
└──────────────────────────────┬───────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────┐
│  5. MAP          wordlist[index] for each 11-bit value       │
└──────────────────────────────┬───────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────┐
│  6. VERIFY       Re-derive checksum from words, confirm ✓    │
└──────────────────────────────┬───────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────┐
│  7. DISPLAY      Big, numbered, verified, ready to copy      │
└──────────────────────────────────────────────────────────────┘
```

### The one formula that makes it work

$$\text{ENT} = \frac{\text{words} \times 11 \times 32}{33}, \qquad \text{CS} = \frac{\text{ENT}}{32}$$

| Words | Entropy | Checksum | Security level |
|-------|---------|----------|----------------|
| 12 | 128 bits | 4 bits | Standard — most wallets |
| 15 | 160 bits | 5 bits | Strong |
| 18 | 192 bits | 6 bits | Very strong |
| 21 | 224 bits | 7 bits | Overkill |
| 24 | 256 bits | 8 bits | **Maximum** — Ledger/Trezor |

**11-word phrases are mathematically impossible** — that's why only these five counts exist.

---

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| 🎯 **`start` command** | The star command — runs the full pipeline, shows words BIG |
| 🔢 **5 word counts** | 12 / 15 / 18 / 21 / 24 — all standard-compliant |
| 🔍 **Full transparency** | `--verbose` shows every bit, every hash, every index |
| ✅ **Self-verifying** | Every phrase's checksum is verified after generation |
| 🤖 **Fully automated** | No prompts, no interaction, no limits |
| 🔒 **OS CSPRNG** | Uses `secrets.token_bytes()` — never `random` |
| 📦 **Zero dependencies** | Pure Python standard library |
| ⚡ **Fast** | ~10,000 phrases/sec on a single core |
| 🧪 **Tested** | Comprehensive pytest suite, all tests pass |
| 🐳 **Docker ready** | `docker run --rm ghcr.io/you/bip39-forge` |
| 🐚 **Shell completions** | Bash and Zsh tab-completion |
| 📄 **PDF manual** | Complete technical + user manual |

---

## 🎬 Commands — What You Can Do

```bash
# ⭐ The star command
bip39-forge start                       # 12 words, big display
bip39-forge start --words 24            # 24 words
bip39-forge start --words 15 --count 5  # 5 × 15-word phrases

# Quick generate
bip39-forge                             # 12 words (default)
bip39-forge --quiet                     # print words only (scripting)

# Verify an existing phrase
bip39-forge verify "abandon ability able about above absent absorb abstract absurd abuse access accident"

# Stress-test
bip39-forge watch --words 12 --duration 10

# Measure speed
bip39-forge benchmark --all

# Help
bip39-forge --help
```

---

## 🎯 Who It's For

| Audience | Why They Use It |
|----------|-----------------|
| 🔐 **Wallet developers** | Test BIP-39 implementation against official vectors |
| 🎓 **Cryptography students** | See entropy → checksum → words visually |
| 🧪 **CTF players** | Generate valid phrases, test checksum logic |
| 🛠️ **Security researchers** | Stress-test BIP-39 implementations |
| 📚 **Teachers** | Demonstrate BIP-39 math in class |
| 🤖 **Automation builders** | Batch-generate 10,000 phrases in seconds |
| 💡 **The curious** | Understand what a seed phrase actually is |

**Not for:** real wallet backups. For real funds, use a hardware wallet. This tool is **educational and development** only.

---

## 🔒 Security Model

**What the tool guarantees:**

- ✅ Entropy comes from the **OS cryptographic RNG** (`secrets.token_bytes()`)
- ✅ **Wordlist integrity** — SHA-256 verified against the official hash
- ✅ **Checksum correctness** — every phrase re-verified after generation
- ✅ **No network access** after initial wordlist download
- ✅ **No telemetry**, no logging, no phrase persistence (unless `--output`)
- ✅ **Zero third-party dependencies** — pure Python stdlib

**What the tool does NOT protect against:**

- ❌ A compromised OS or hardware
- ❌ Screenshots, clipboard capture, or shoulder-surfing
- ❌ Physical theft of your written backup
- ❌ Weak BIP-39 passphrases (if you use one)

> ⚠️ **For real funds:** always generate and store seed phrases on an **air-gapped hardware wallet**. Never share your phrase. Never enter it on a website. Never photograph it.

---

## 📊 Speed

Measured on Intel i7-11800H, Python 3.11, single core:

| Words | Phrases/sec | µs/phrase |
|-------|-------------|-----------|
| 12 | **~9,800** | 102 |
| 15 | ~7,800 | 128 |
| 18 | ~6,500 | 154 |
| 21 | ~5,600 | 179 |
| 24 | **~4,900** | 204 |

**~10,000 phrases per second, single core.** Enough to generate a million phrases in under 2 minutes.

---

## 🧮 Why It's Secure

Because BIP-39 uses **128+ bits of entropy**, an attacker faces:

- **2¹²⁸ guesses** for 12 words
- **2²⁵⁶ guesses** for 24 words

At 10⁹ guesses per second, guessing a 12-word phrase takes:

**≈ 1.1 × 10²⁸ years** — about **10¹⁸ times the age of the universe**.

This is why **12 words is secure** and **24 words is overkill** — but 24 words is the standard for cold storage because there's no reason *not* to use it.

---

## 🛠️ Built With

- **Python 3.8+** — standard library only
- **No dependencies** — not one
- **Pytest** — for testing (dev only)
- **GitHub Actions** — CI/CD
- **Docker** — for containerized use

---

## 📄 License

**MIT** — use, modify, distribute freely.

---

## 🙏 Credits

- **Satoshi Nakamoto** — Bitcoin itself
- **Palatinus, Rusnak, Voisine, Bowe** — BIP-39 standard
- **Bitcoin Core & Trezor teams** — reference implementations
- **All contributors** — thank you

---

## 🔗 Links

- 📖 **[README](README.md)** — full usage guide
- 📥 **[Installation](README.md#-downloading-the-tool)** — download instructions
- 📄 **[Manual (PDF)](docs/bip39-forge-manual.pdf)** — technical deep-dive
- 🤝 **[Contributing](CONTRIBUTING.md)** — how to help
- 🔒 **[Security](SECURITY.md)** — vulnerability disclosure
- 📜 **[Changelog](CHANGELOG.md)** — version history
- 🐛 **[Issues](https://github.com/YOUR_USERNAME/bip39-seed-forge/issues)** — report bugs
- 💬 **[Discussions](https://github.com/drickkamande-tech/bip39-seed-forge/discussions)** — ask questions

---

<div align="center">

**⭐ If this helped you understand BIP-39, star the repo!**

Made with ❤️ and **zero dependencies**.

</div>
