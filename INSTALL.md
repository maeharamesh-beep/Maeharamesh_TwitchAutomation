# Installation Guide

This document walks you through setting up both projects from scratch on a clean machine.

---

## Prerequisites

| Requirement | Minimum version | How to check |
|-------------|----------------|--------------|
| Python | 3.9+ | `python --version` |
| pip | latest | `pip --version` |
| Google Chrome | Any recent version | Open Chrome → `...` → Help → About |
| Git | Any | `git --version` |

> **chromedriver** is managed **automatically** by Selenium Manager (bundled with Selenium 4.6+). You do not need to download or install it manually.

---

## 1. Clone the Repository

```bash
git clone https://github.com/rishikrishna3/MR_Assignment.git
cd MR_Assignment
```

---

## 2. Part A — UI Automation Setup

```bash
cd twitch-ui-automation
pip install -r requirements.txt
```

**What gets installed:**

| Package | Purpose |
|---------|---------|
| `selenium` | Controls the Chrome browser |
| `webdriver-manager` | Downloads the correct chromedriver automatically |
| `pytest` | Runs and reports the tests |
| `pytest-html` | Generates an HTML test report |
| `Pillow` | Screenshot utilities |

### Verify the install

```bash
python -c "from selenium import webdriver; print('Selenium OK')"
```

### Run the UI tests

```bash
# Requires an unrestricted internet connection (twitch.tv must be reachable)
pytest -v

# No visible browser window
pytest -v --headless

# Generate an HTML report
pytest -v --html=reports/report.html --self-contained-html
```

Screenshots are saved to `twitch-ui-automation/screenshots/streamer_page.png` after a successful run.

---

## 3. Part B — API Automation Setup

```bash
cd ../api-automation
pip install -r requirements.txt
```

**What gets installed:**

| Package | Purpose |
|---------|---------|
| `requests` | Sends HTTP requests to the API |
| `pytest` | Runs and reports the tests |
| `pytest-html` | Generates an HTML test report |

### Verify the install

```bash
python -c "import requests; print(requests.get('https://jsonplaceholder.typicode.com/posts/1').status_code)"
# Should print: 200
```

### Run the API tests

```bash
# Run all 36 tests
pytest -v

# Generate an HTML report
pytest -v --html=reports/report.html --self-contained-html

# Run a single test class only
pytest tests/test_jsonplaceholder.py::TestCreatePost -v
```

---

## 4. Running Both Suites from the Root

```bash
# From the repo root
cd twitch-ui-automation && pytest -v
cd ../api-automation && pytest -v
```

---

## Troubleshooting

| Problem | Cause | Fix |
|---------|-------|-----|
| `ERR_SSL_VERSION_OR_CIPHER_MISMATCH` | Corporate proxy blocking twitch.tv | Use a personal/hotspot connection |
| `OSError: [WinError 193] not a valid Win32 application` | Wrong-arch chromedriver cached | Delete `%USERPROFILE%\.wdm\drivers\chromedriver` and re-run |
| `ModuleNotFoundError: No module named 'selenium'` | Wrong Python environment active | Confirm `python --version` matches the env where you ran `pip install` |
| `WebDriverException: chrome not reachable` | Chrome not installed | Install Google Chrome from https://www.google.com/chrome |
| `ConnectionError` on API tests | No internet / proxy blocking | Check your network connection |
