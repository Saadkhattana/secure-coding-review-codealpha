# Secure Coding Review — CodeAlpha Internship (Task 3)

## ⚠️ Disclaimer
This repository contains a **deliberately vulnerable Flask application** (`app.py`), built purely for educational purposes as part of a Secure Coding Review exercise. It is **not** meant to be deployed publicly or used in production. Run it only on `localhost` for learning.

## 📌 Project Overview
As part of my CodeAlpha Cybersecurity Internship (Task 3), I built a small, intentionally insecure web application and performed a full security code review on it — combining **manual code inspection** with **automated static analysis (Bandit)** — following the **OWASP Top 10** framework.

## 🎯 Objectives
- Select a programming language and application to audit (Python/Flask)
- Perform a code review to identify security vulnerabilities
- Use static analysis tools (Bandit) and manual inspection methods
- Provide recommendations and best practices for secure coding
- Document findings and suggest remediation steps

## 🛠️ Tools Used
- **Language:** Python 3 (Flask)
- **Static Analyzer:** [Bandit](https://bandit.readthedocs.io/)
- **Method:** Manual code review + automated scanning

## 🐞 Vulnerabilities Identified

| # | Vulnerability | OWASP Category | Severity | Detected By |
|---|---|---|---|---|
| 1 | SQL Injection (login) | A03: Injection | High | Manual + Bandit |
| 2 | Cross-Site Scripting (XSS) | A03: Injection | High | Manual only |
| 3 | OS Command Injection (ping tool) | A03: Injection | Critical | Manual + Bandit |
| 4 | Plaintext password storage | A02: Cryptographic Failures | High | Manual |
| 5 | Weak hash algorithm (MD5) | A02: Cryptographic Failures | High | Bandit |
| 6 | Hardcoded secret key | A02: Cryptographic Failures | Medium | Bandit |
| 7 | Debug mode enabled | A05: Security Misconfiguration | High | Bandit |
| 8 | Bind to all network interfaces | A05: Security Misconfiguration | Medium | Bandit |

Full details, proof-of-concept, and remediation steps are in [`report.docx`](./report.docx) / [`report.pdf`](./report.pdf).

## 🔧 How to Run (for learning purposes only)
```bash
pip install -r requirements.txt
python app.py
```
Then open `http://127.0.0.1:5000` in your browser.

## ✅ Key Recommendations
- Use parameterized queries / ORM instead of string concatenation for SQL
- Escape/sanitize all user input rendered into HTML (Jinja2 auto-escaping)
- Never pass user input to `os.popen()` or `subprocess` with `shell=True`
- Hash passwords with bcrypt/argon2, never store or hash with MD5
- Store secrets in environment variables, not in source code
- Disable `debug=True` and avoid `host="0.0.0.0"` in production

## 📚 What I Learned
This task gave me hands-on experience identifying and reasoning about the OWASP Top 10 vulnerability classes, running static analysis tools like Bandit, and understanding why manual review remains essential — Bandit did not flag the XSS vulnerability, which was only caught by manual inspection.

---
*Part of my CodeAlpha Cybersecurity Internship — Task 3: Secure Coding Review*
