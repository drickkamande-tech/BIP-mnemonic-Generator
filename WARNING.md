# ⚠️ WARNING — Legal Disclaimer & Liability Notice

**READ THIS CAREFULLY BEFORE USING BIP-39 SEED FORGE.**

---

## 🚨 Critical Warning

> **THE AUTHORS AND CONTRIBUTORS OF BIP-39 SEED FORGE ARE NOT RESPONSIBLE FOR ANY LOSS OF FUNDS, DATA, OR OTHER DAMAGES ARISING FROM THE USE OF THIS SOFTWARE.**

By downloading, installing, running, or otherwise using this software, you acknowledge and agree to the terms below.

---

## 📋 Table of Contents

- [1. No Warranty](#1-no-warranty)
- [2. Not Financial Advice](#2-not-financial-advice)
- [3. Educational Purpose Only](#3-educational-purpose-only)
- [4. Do Not Use for Real Funds](#4-do-not-use-for-real-funds)
- [5. User Responsibility](#5-user-responsibility)
- [6. Cryptographic Risks](#6-cryptographic-risks)
- [7. Environment Risks](#7-environment-risks)
- [8. Legal Compliance](#8-legal-compliance)
- [9. Limitation of Liability](#9-limitation-of-liability)
- [10. Indemnification](#10-indemnification)
- [11. No Support Guarantee](#11-no-support-guarantee)
- [12. Changes to This Disclaimer](#12-changes-to-this-disclaimer)

---

## 1. No Warranty

This software is provided **"AS IS"**, without warranty of any kind, express or implied, including but not limited to:

- The warranties of **merchantability**
- **Fitness for a particular purpose**
- **Non-infringement**
- **Correctness of cryptographic output**
- **Security against attack**
- **Compatibility with any specific wallet or service**

The authors make **no guarantee** that:

- Generated seed phrases will be accepted by any particular wallet
- Generated seed phrases are unpredictable or secure on your system
- The tool is free of bugs, errors, or vulnerabilities
- The tool will work on your operating system or Python version

**Use at your own risk.**

---

## 2. Not Financial Advice

Nothing in this software, its documentation, or its output constitutes:

- Financial advice
- Investment advice
- Trading advice
- Tax advice
- Legal advice
- Security advice

The authors are **not** financial advisors, investment professionals, or licensed security consultants.

**Consult a qualified professional** before making any financial or security decision.

---

## 3. Educational Purpose Only

**BIP-39 Seed Forge is provided for educational and development purposes only.**

Its intended uses are:

- ✅ Learning how BIP-39 works
- ✅ Testing wallet implementations
- ✅ Understanding cryptographic pipelines
- ✅ Educational demonstrations
- ✅ Research and experimentation

Its **unintended** uses include:

- ❌ Generating real wallet backups
- ❌ Storing real funds
- ❌ Production wallet deployments
- ❌ Any use involving real value

---

## 4. Do Not Use for Real Funds

> **🚫 NEVER USE THIS TOOL TO GENERATE SEED PHRASES FOR REAL CRYPTOCURRENCY FUNDS.**

**For real funds, use a hardware wallet** (Ledger, Trezor, Coldcard, etc.) that generates entropy **offline** on a **dedicated secure element**.

This tool runs on a **general-purpose computer** which may be:

- Compromised by malware
- Infected with keyloggers
- Monitored by screen-capture tools
- Connected to the internet
- Used by others
- Subject to physical access

**Any of these can compromise your seed phrase.**

If you ignore this warning and lose funds, **the authors are not responsible.**

---

## 5. User Responsibility

You are **solely responsible** for:

- ✅ **Verifying** the tool works correctly before trusting it
- ✅ **Auditing** the source code (it's open source — read it)
- ✅ **Testing** with small amounts before large amounts
- ✅ **Securing** your device and environment
- ✅ **Backing up** your seed phrase safely
- ✅ **Storing** your seed phrase offline
- ✅ **Never sharing** your seed phrase with anyone
- ✅ **Complying** with all applicable laws
- ✅ **Paying** any taxes on cryptocurrency transactions
- ✅ **Reporting** security issues responsibly

**The authors do not know your situation.** They cannot advise you on what is safe for you.

---

## 6. Cryptographic Risks

### 6.1 Entropy quality

This tool uses `secrets.token_bytes()` — the OS cryptographic random generator. However:

- **The OS RNG may be compromised** on a vulnerable system
- **Virtual machines** may have weak entropy sources
- **Containers** may share host entropy
- **Embedded systems** may lack sufficient entropy
- **Compromised kernels** can lie about randomness

**You cannot verify** the actual entropy quality without specialized tools.

### 6.2 Wordlist integrity

The tool verifies the BIP-39 English wordlist via SHA-256 on load. However:

- **The verification hash itself** could theoretically be compromised
- **The download** of the wordlist could be intercepted (mitigated by HTTPS, not eliminated)
- **Local file tampering** could occur after download

### 6.3 Side-channel attacks

The tool does **not** protect against:

- **Timing attacks**
- **Power analysis** (relevant to hardware)
- **Electromagnetic emanations**
- **Cache timing**

### 6.4 Supply chain

This tool has **zero third-party dependencies** — but:

- **Python itself** could be compromised
- **The OS** could be compromised
- **The git repository** could be modified
- **The Docker image** could be tampered with

### 6.5 Quantum computing

**BIP-39 is not quantum-resistant.** A sufficiently large quantum computer running **Shor's algorithm** could break any Bitcoin key derived from a BIP-39 phrase.

For **post-quantum security**, use a **quantum-resistant wallet** when available.

---

## 7. Environment Risks

This tool assumes a **trusted computing environment**. It does **not** protect against:

| Threat | Description |
|--------|-------------|
| 🦠 **Malware** | Any malicious software on your system |
| ⌨️ **Keyloggers** | Software or hardware capturing keystrokes |
| 📸 **Screen capture** | Software capturing your display |
| 📋 **Clipboard hijacking** | Software reading your clipboard |
| 🌐 **Network monitoring** | Traffic analysis |
| 👥 **Physical access** | Someone using your device |
| 🔓 **Compromised OS** | Rootkits, kernel exploits |
| 🎭 **Phishing** | Fake versions of this tool |
| 📦 **Fake packages** | Malicious packages with similar names |

**If your environment is compromised, no tool can protect you.**

---

## 8. Legal Compliance

You are **solely responsible** for ensuring your use of this software complies with all applicable laws in your jurisdiction, including:

- **Cryptocurrency regulations**
- **Export controls**
- **Anti-money laundering (AML)** laws
- **Know-your-customer (KYC)** requirements
- **Tax laws**
- **Data protection laws** (GDPR, CCPA, etc.)
- **Sanctions** (OFAC, EU, UN)

**The authors do not provide legal advice.** Consult a qualified lawyer.

---

## 9. Limitation of Liability

**TO THE MAXIMUM EXTENT PERMITTED BY APPLICABLE LAW:**

> **IN NO EVENT SHALL THE AUTHORS, CONTRIBUTORS, MAINTAINERS, OR COPYRIGHT HOLDERS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES** (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) **HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY**, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

**This includes, without limitation:**

- 💸 Loss of cryptocurrency funds
- 🔑 Loss of private keys
- 📝 Loss of seed phrases
- 💾 Loss of data
- ⏱️ Loss of time
- 💰 Loss of profits or revenue
- 🏢 Business interruption
- 📉 Loss of goodwill
- ⚖️ Legal fees
- 🩺 Emotional distress
- 🔥 Any other loss

**This limitation applies regardless of whether the loss was foreseeable or whether the authors were advised of the possibility of such loss.**

---

## 10. Indemnification

You agree to **indemnify, defend, and hold harmless** the authors, contributors, maintainers, and copyright holders from and against **any and all claims, damages, losses, liabilities, costs, and expenses** (including reasonable legal fees) arising from:

- Your use of this software
- Your violation of this disclaimer
- Your violation of any law or regulation
- Your violation of any third-party rights
- Any claim that your use of this software caused damage to another party

---

## 11. No Support Guarantee

The authors and contributors provide this software **as a volunteer effort**. They are **not obligated** to:

- Provide support
- Fix bugs
- Respond to issues
- Update the software
- Provide documentation
- Answer questions
- Maintain compatibility with any specific system

**Support is provided on a best-effort, as-time-permits basis.**

---

## 12. Changes to This Disclaimer

The authors reserve the right to **modify this disclaimer at any time** without notice. Changes take effect immediately upon being committed to the repository.

**It is your responsibility** to periodically review this file for changes.

**Continued use of this software after changes constitutes acceptance of those changes.**

---

## 📌 Summary

**By using BIP-39 Seed Forge, you acknowledge and agree that:**

1. ⚠️ The software is provided **AS IS**, with **no warranty**
2. 🚫 You will **NOT use it for real funds**
3. 🔒 You are **solely responsible** for your own security
4. 💸 The authors are **NOT responsible** for any loss
5. 📚 This tool is for **educational purposes only**
6. ⚖️ You will **comply with all applicable laws**
7. 🧑‍⚖️ You will **consult a professional** for financial, legal, or security advice
8. ✋ You **use this software at your own risk**

---

## 📞 Report Security Issues

**Do NOT open a public issue for security vulnerabilities.**

Email: **DericEsac@protonmail.com**

See **[SECURITY.md](SECURITY.md)** for full policy.

---

## 📄 Related Documents

- [LICENSE](LICENSE) — MIT license terms
- [SECURITY.md](SECURITY.md) — security policy
- [CONTRIBUTING.md](CONTRIBUTING.md) — contribution guidelines
- [README.md](README.md) — main documentation

---

<div align="center">

**🚨 IF YOU LOSE FUNDS BECAUSE YOU IGNORED THIS WARNING, THE AUTHORS ARE NOT RESPONSIBLE. 🚨**

**FOR REAL FUNDS: USE A HARDWARE WALLET.**

**This tool is for educational and development use only.**

</div>
