# 🔒 Security Policy

## Supported Versions

| Version | Supported          |
|---------|--------------------|
| 3.x     | ✅ Active          |
| 2.x     | ✅ Security fixes  |
| 1.x     | ❌ End of life     |

## Reporting a Vulnerability

**Please DO NOT open a public issue.**

Email **DericEsac@protonmail.com** with:

- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if any)

### Response timeline

- **24 hours:** Acknowledgment
- **72 hours:** Initial assessment
- **7 days:** Fix or mitigation plan
- **30 days:** Public disclosure (coordinated)

## Cryptographic Guarantees

| Property | Implementation |
|----------|----------------|
| **Entropy source** | `secrets.token_bytes()` — OS CSPRNG |
| **Never uses `random`** | Verified by static analysis |
| **Wordlist integrity** | SHA-256 verified on load |
| **Checksum verification** | Every phrase self-verified |
| **No network** | Zero outbound requests after wordlist download |
| **No telemetry** | Zero analytics, zero logging |
| **No phrase logging** | Phrases never written to disk unless `--output` given |

## Threat Model

### What this tool protects against

- ✅ **Predictable entropy** — uses OS CSPRNG, not `random`
- ✅ **Wordlist tampering** — SHA-256 verified
- ✅ **Corrupted phrases** — checksum verified
- ✅ **Man-in-the-middle** — wordlist cached after first load

### What this tool does NOT protect against

- ❌ **Compromised OS** — if attacker controls your machine, no tool helps
- ❌ **Screenshots/clipboard** — copy your phrase securely
- ❌ **Weak passphrase** — if you use one, it must be strong
- ❌ **Physical access** — secure your device

## Best Practices

> ⚠️ **For real funds, use a hardware wallet.**

- Generate phrases **offline** on an air-gapped device
- Never photograph or screenshot your seed phrase
- Never type it into an internet-connected device
- Store on **paper** or **metal** in a secure location
-
