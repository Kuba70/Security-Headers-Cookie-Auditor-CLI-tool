# 🛡️ Web Security Headers & Cookie Auditor

A lightweight Python CLI tool for automated HTTP security header checks and dynamic cookie policy auditing using Playwright. 

It evaluates whether web applications implement standard security headers (CSP, HSTS, etc.) and correctly configure sensitive cookie flags (Secure, HttpOnly, SameSite).

---

## ✨ Features

* HTTP Header Analysis: Quickly checks for missing security-related HTTP headers using requests.
* Dynamic Cookie Inspection: Uses headless Chromium via Playwright to load pages, capture dynamically set cookies, and audit their security flags.
* Automated Banner Handling: Detects and automatically clicks common GDPR/Cookie consent popups to capture post-consent session cookies.
* Cross-Platform: Uses OS-agnostic path handling and standard libraries suitable for CI/CD environments.

---

## 🚀 Getting Started

### Prerequisites

* Python 3.8 or higher
* Node.js / Playwright browser binaries

### Installation

1. Clone the repository:
   git clone https://github.com/Kuba70/Security-Headers-Cookie-Auditor-CLI-tool.git

2. Create and activate a virtual environment:
   python -m venv .venv
   
## On Windows:
    
        .venv\Scripts\activate
   
## On Linux/macOS:
    source .venv/bin/activate

## Install dependencies:
        pip install -r requirements.txt
        playwright install chromium

---

## 💻 Usage

Run the auditor against any web application using the -w or --web flag:

python main.py -w https://example.com

---

## 🔍 Audited Parameters

### Security Headers
* Content-Security-Policy
* Strict-Transport-Security (HSTS)
* X-Frame-Options
* X-Content-Type-Options

### Cookie Security Flags
* Secure: Ensures cookies are transmitted solely over HTTPS.
* HttpOnly: Prevents JavaScript access to mitigate XSS attacks.
* SameSite: Protects against Cross-Site Request Forgery (CSRF).

---

## 🛠️ Built With

* Requests - For standard HTTP/HTTPS inspections.
* Playwright for Python - For browser automation and dynamic cookie capturing.
* Argparse - For command-line argument parsing.

---

## 📄 License

This project is licensed under the MIT License.