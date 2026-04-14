# Twitch UI Automation

Selenium-based end-to-end test for the Twitch search flow, running inside **Chrome Mobile Emulation** (390 × 844, Pixel 4 user-agent).

---

## Test Case

| # | Step | Description |
|---|------|-------------|
| 1 | Open Twitch | Navigate to `https://www.twitch.tv` |
| 2 | Click Search | Tap the search icon in the mobile header |
| 3 | Type query | Enter **"StarCraft II"** in the search box |
| 4 | Scroll | Scroll down **2 times** (600 px each) to load more results |
| 5 | Select streamer | Click the first visible streamer card |
| 6 | Screenshot | Wait for the streamer page to load, handle any modal/pop-up, take a screenshot |

---

## Project Structure

```
twitch-ui-automation/
├── conftest.py              # pytest fixtures (session-scoped WebDriver)
├── pytest.ini               # pytest configuration
├── requirements.txt         # Python dependencies
├── pages/
│   ├── base_page.py         # Reusable Selenium helpers (click, scroll, wait…)
│   ├── home_page.py         # Twitch home — open URL, dismiss banners, click search
│   ├── search_page.py       # Search — type query, scroll, click streamer
│   └── streamer_page.py     # Streamer page — modal handling, wait, screenshot
├── tests/
│   └── test_twitch_search.py
├── utils/
│   ├── driver_factory.py    # Chrome + mobile emulation factory
│   └── __init__.py
└── screenshots/             # Auto-created; stores captured screenshots
```

**Design pattern:** Page Object Model (POM) — each page is a class that encapsulates its own locators and actions. Tests only call high-level methods and make assertions.

---

## Prerequisites

- Python 3.9+
- Google Chrome installed
- `chromedriver` is managed automatically by **webdriver-manager**

---

## Installation

```bash
cd twitch-ui-automation
pip install -r requirements.txt
```

---

## Running the Tests

```bash
# Standard run (opens a visible browser)
pytest

# Headless run (no browser window)
pytest --headless

# With HTML report
pytest --html=reports/report.html --self-contained-html
```

---

## Demo

> Add your GIF here after recording a local run (e.g. with ShareX or LICEcap).

![Test run demo](demo.gif)

---

## Modal / Pop-up Handling

The `StreamerPage.handle_modals()` method silently attempts to dismiss, in order:

1. Cookie / GDPR consent banner
2. Mature-content gate ("Start watching")
3. Ad overlay skip button
4. Generic modal close (×) button

Each step is **best-effort** — if the element is absent it is skipped without failing the test.
