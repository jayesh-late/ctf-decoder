# ⚡ The Ultimate CTF Decoder

A lightweight, zero-dependency Python command-line utility built to speed up decoding, classical cipher analysis, URL unquoting, and one-way hash generation during security labs and CTF challenges.

---

## ✨ Features

* **Encodings & Representations**
  * `hex` — Hexadecimal decoding (automatically strips `0x` prefixes, spaces, and `:` delimiters)
  * `base64` — Base64 decoding
  * `base32` — Base32 decoding
  * `base85` — Base85 (ASCII85) decoding
  * `binary` — Space-tolerant 8-bit binary-to-ASCII decoding
  * `decimal` — Space-separated ASCII decimal-to-text conversion
* **Classical Ciphers**
  * `rot13` — ROT13 substitution cipher decoding
  * `rot47` — ROT47 ASCII printable character shift decoding
  * `atbash` — Case-preserving Atbash mirror cipher decoding
  * `caesar` — Automated brute-force across all 25 alphabetic shifts
* **Web & Utility**
  * `url` — URL / percent-encoding decoding (`urllib.parse.unquote`)
* **Cryptographic Hashes (One-Way)**
  * `md5` — Generate MD5 hex digest
  * `sha1` — Generate SHA-1 hex digest
  * `sha256` — Generate SHA-256 hex digest

---

## 🛠️ Tech Stack & Requirements

* **Language:** Python 3.x
* **Dependencies:** None (uses only Python's standard library: `codecs`, `base64`, `binascii`, `urllib.parse`, and `hashlib`)

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone [https://github.com/jayesh-late/](https://github.com/jayesh-late/)<your-repo-name>.git
cd <your-repo-name>