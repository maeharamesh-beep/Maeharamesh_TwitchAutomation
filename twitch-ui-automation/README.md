# Twitch UI Automation — Selenium Testing Framework

End-to-end test automation for **Twitch.tv** search flow using Selenium 4, pytest, and the **Page Object Model** pattern. Tests run in **Chrome Mobile Emulation** (390×844 device).

---

## Project Overview 

This project automates a complete user workflow on Twitch:
1. Navigate to the Twitch home page
2. Click the search icon
3. Search for "_StarCraft II_"
4. Scroll the results **2 times**
5. Click on the first visible streamer
6. Handle any modal dialogs (cookie banners, mature-content gates, ads)
7. Wait for content to load and capture a screenshot

---

## Demo

![Twitch Automation Demo](TwitchAutomation.gif)

---

## Project Structure

```
Twitch-UI-Automation/
├── conftest.py                 # pytest session fixture for WebDriver
├── pytest.ini                  # pytest configuration
├── requirements.txt            # Python dependencies
│
├── pages/                      # Page Object Model classes
│   ├── __init__.py
│   ├── base_page.py           # Reusable Selenium helpers (click, wait, scroll)
│   ├── home_page.py           # Twitch home page — open, dismiss banners, search
│   ├── search_page.py         # Search results — type query, scroll, select streamer
│   └── streamer_page.py       # Streamer channel — handle modals, screenshot
│
├── tests/                      # Test cases
│   ├── __init__.py
│   └── test_twitch_search.py  # Main 6-step E2E test
│
├── utils/                      # Utilities
│   ├── __init__.py
│   └── driver_factory.py       # Chrome + mobile emulation setup
│
└── screenshots/                # Auto-created; stores test screenshots
```

---

## How It Works

### Page Object Model (POM)

Each page of the application is represented as a Python class:

- **`HomePage`** — handles navigation, cookie dismissal, search icon interaction
- **`SearchPage`** — handles search input, scrolling, streamer selection
- **`StreamerPage`** — handles modal dismissal, wait for content, screenshot capture
- **`BasePage`** — provides reusable methods (click, type, wait, scroll) for all pages

This design keeps tests clean and decoupled from Selenium details.

### Mobile Emulation

The `DriverFactory` class configures Chrome to emulate a mobile device:
- **Device dimensions:** 390 × 844 (Pixel 4)
- **Pixel ratio:** 3.0 (high-DPI)
- **Touch enabled:** Yes
- **User-Agent:** Mobile Chrome

To change the device, edit the `_MOBILE_EMULATION` dictionary in `utils/driver_factory.py`.

### Modal Handling

The `StreamerPage.handle_modals()` method attempts to dismiss common overlays in order:
1. Cookie consent banner
2. Mature-content gate ("Start watching")
3. Ad skip button
4. Generic close button (×)

Each dismissal is **best-effort** — if an element is not found, it's silently skipped.

### Explicit Waits

All element interactions use `WebDriverWait` with explicit conditions:
- `EC.presence_of_element_located()` — element exists in DOM
- `EC.visibility_of_element_located()` — element is visible on screen
- `EC.element_to_be_clickable()` — element is ready for interaction
- Custom `wait_for_page_load()` — document.readyState == "complete"

No `time.sleep()` calls except for brief post-scroll pauses to allow rendering.

---

## Prerequisites

| Requirement | Min Version | Check |
|---|---|---|
| Python | 3.9+ | `python --version` |
| pip | Latest | `pip --version` |
| Google Chrome | Any recent | `chrome://version/` |
| Git | Any | `git --version` |

**Note:** `chromedriver` is managed automatically by Selenium Manager (Selenium 4.6+).

---

## Installation

```bash
# Clone or extract the project
cd Twitch-UI-Automation

# Install dependencies
pip install -r requirements.txt
```

### Verify Installation

```bash
python -c "from selenium import webdriver; from pages.home_page import HomePage; print('✓ Selenium OK')"
```

---

## Running the Tests

### Default (visible browser)
```bash
pytest
```

### Headless mode (no browser window)
```bash
pytest --headless
```

### With verbose output
```bash
pytest -v
```

### Generate HTML report
```bash
pytest --html=reports/report.html --self-contained-html
```

### Run specific test
```bash
pytest tests/test_twitch_search.py::TestTwitchSearch::test_search_and_screenshot -v
```

---

## Test Output

The test will:
- Launch Chrome in mobile emulation mode
- Perform all 6 steps of the search flow
- Generate debug screenshots in `screenshots/`:
  - `debug_home_page.png` — Twitch home state before search
  - `streamer_page.png` — Final streamer channel screenshot

### Example Console Output

```
============================= test session starts ==============================
tests/test_twitch_search.py::TestTwitchSearch::test_search_and_screenshot PASSED
============================== 1 passed in 45s ===============================
```

---

## Validation Checks

The test verifies:

1. ✅ Successfully navigates to `https://www.twitch.tv`
2. ✅ Dismisses any cookie/consent banners
3. ✅ Search icon is clickable
4. ✅ Search input accepts text and submits
5. ✅ Results page loads with `/search` in URL
6. ✅ Scrolling triggers result pagination
7. ✅ First streamer card is clickable
8. ✅ Navigation to streamer channel succeeds
9. ✅ Modal dialogs are dismissed
10. ✅ Content loads (video player detected or timeout fallback)
11. ✅ Screenshot is captured successfully
12. ✅ Final URL contains `twitch.tv`

---

## Tech Stack

| Technology | Version | Purpose |
|---|---|---|
| **Selenium** | 4.20.0 | Browser automation |
| **webdriver-manager** | 4.0.1 | Auto-manage chromedriver |
| **pytest** | 8.2.0 | Test runner & assertions |
| **pytest-html** | 4.1.1 | HTML report generation |
| **Pillow** | 10.3.0 | Screenshot utilities |

---

## Design Patterns & Best Practices

### 1. **Page Object Model (POM)**
- Locators are encapsulated within page classes
- Test code never directly uses `find_element()` or raw Selenium
- Changes to UI selectors only require updating page classes

### 2. **Explicit Waits**
- Every element lookup waits until the element is present/visible
- No arbitrary `time.sleep()` calls (immature and unreliable)
- Timeouts are configurable per scenario

### 3. **Best-Effort Modal Handling**
- Modal dismissal does not fail the test if elements are absent
- Graceful degradation — the test continues regardless

### 4. **Session-Scoped Fixture**
- Single WebDriver instance reused for the entire test session
- Faster than creating a new browser for each test
- Automatic cleanup via `yield`

### 5. **Logging**
- All actions logged at DEBUG level for detailed troubleshooting
- Errors logged at INFO level
- Pytest's `log_cli` displays logs in real-time

---

## Troubleshooting

### SSL/TLS Errors
```
SSL: CERTIFICATE_VERIFY_FAILED
```
**Solution:** The driver ignores SSL errors — this should not block tests. If it persists, check your network proxy settings.

### "Element not found" / Timeout
Twitch dynamically loads content. Increase timeout in `BasePage.DEFAULT_TIMEOUT` (default: 15s).

### Chrome crash / renderer process exited
Add more stability flags to `DriverFactory.create_driver()`:
```python
options.add_argument("--disable-crash-reporter")
```

### Screenshots not saved
Verify that `screenshots/` directory exists and is writable:
```bash
ls -la screenshots/
```

---

## Questions or Issues?

For bugs, feature requests, or improvements, please open an issue or contact the maintainers.

Happy testing! 🚀
