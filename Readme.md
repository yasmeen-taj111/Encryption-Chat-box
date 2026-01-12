# Secure Messaging with AES-256 (Python)

A simple **Python-based tool** that demonstrates how modern messaging apps like **WhatsApp** or **Signal** protect your privacy using **symmetric encryption**.

This project uses the **AES-256 encryption standard** to securely encrypt and decrypt messages using a shared secret password.

---

## What Does This Do?

When you send a message over the internet, anyone “listening” on the network can usually read it.  
This program fixes that by:

- **Scrambling your text** into unreadable gibberish using a **secret password**
- **Unscrambling the message** only when it reaches someone who has the **matching password**
- Demonstrating **end-to-end encryption concepts** in a simple and beginner-friendly way

---

## Core Concept: Symmetric Encryption

- The **same secret key (password)** is used for:
  - Encrypting the message
  - Decrypting the message
- This is how many real-world secure messaging systems work at a fundamental level

---

## Why AES-256?

- **AES (Advanced Encryption Standard)** is trusted worldwide
- **256-bit keys** provide extremely strong security
- Used by:
  - Secure messaging apps
