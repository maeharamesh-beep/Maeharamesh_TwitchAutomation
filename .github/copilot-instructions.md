# AQA Home Assignment — Copilot Instructions

## Assignment Brief

### A. Web App Testing (UI Automation)

> We are evaluating scalable framework designs.

The tests must run using the **Mobile emulator from Google Chrome**.

| Step | Description |
|------|-------------|
| 1 | Go to [https://www.twitch.tv](https://www.twitch.tv) |
| 2 | Click the search icon |
| 3 | Input **StarCraft II** |
| 4 | Scroll down **2 times** |
| 5 | Select one streamer |
| 6 | On the streamer page, wait until all is loaded and take a screenshot |

**Notes:**
- Some streamers will have a modal or pop-up before loading the video; it should be handled as part of the framework.
- The browser must emulate a mobile device (Chrome Mobile Emulation).

---

### B. API Tests

Select any API from **[public-apis/public-apis](https://github.com/public-apis/public-apis)** and write a **minimum of 4 automated test cases**.

**Requirements:**
- Tests results validation
- Use `pytest.mark.parametrize` to reduce code but maintain high coverage
- Include written test cases in table form in the README
- Provide a description of what validation was used and why

---

## Evaluation Criteria

- Attention to detail
- Problem-solving skills
- Test flakiness and reliability
- Coding standards
- Testing approach and methodology
- Scalability of the solution

---

## Tech Stack

- **Language:** Python 3.9+
- **Test Runner:** Pytest
- **UI Automation:** Selenium 4 + WebDriver Manager
- **API Testing:** Requests library
- **Browser:** Google Chrome (with Mobile Emulation)
- **Pattern:** Page Object Model (POM) for UI

---

## Project Structure

```
MR Assignment/
├── .github/
│   └── copilot-instructions.md   ← you are here
├── twitch-ui-automation/          ← Part A: UI tests
│   ├── conftest.py
│   ├── pytest.ini
│   ├── requirements.txt
│   ├── pages/
│   │   ├── base_page.py
│   │   ├── home_page.py
│   │   ├── search_page.py
│   │   └── streamer_page.py
│   ├── tests/
│   │   └── test_twitch_search.py
│   └── utils/
│       └── driver_factory.py
└── api-automation/                ← Part B: API tests
    ├── conftest.py
    ├── pytest.ini
    ├── requirements.txt
    └── tests/
        └── test_jsonplaceholder.py
```

---

## Coding Conventions

- Use Page Object Model — each page is a class; tests only call methods, never touch raw Selenium
- All waits must use explicit waits (`WebDriverWait`) — no `time.sleep()` unless absolutely necessary
- All modal/pop-up handling must be best-effort (silent skip if not present)
- Use `pytest.mark.parametrize` for any test that repeats the same logic with different data
- Screenshots are saved to `twitch-ui-automation/screenshots/`
- Keep locators inside page classes, never in test files
