# AQA Home Assignment

Automated Quality Assurance assessment covering two independent modules:

| Module | What it tests | Tech |
|--------|--------------|------|
| **Part A — UI Automation** | Twitch.tv search flow in Chrome Mobile Emulation | Selenium 4, pytest, Page Object Model |
| **Part B — API Automation** | JSONPlaceholder REST API (posts, users, filtering) | requests, pytest, parametrize |

---

## Repository Structure

```
MR Assignment/
├── README.md                      ← you are here
├── INSTALL.md                     ← step-by-step setup guide
├── .github/
│   └── copilot-instructions.md    ← assignment brief + coding conventions
│
├── twitch-ui-automation/          ← Part A: UI tests
│   ├── conftest.py                # pytest fixtures (session-scoped WebDriver)
│   ├── pytest.ini                 # pytest config
│   ├── requirements.txt           # Selenium, webdriver-manager, pytest
│   ├── pages/
│   │   ├── base_page.py           # Reusable Selenium helpers
│   │   ├── home_page.py           # Twitch home page — open, dismiss banners, click search
│   │   ├── search_page.py         # Search — type query, scroll, click streamer
│   │   └── streamer_page.py       # Streamer page — modal handling, wait, screenshot
│   ├── tests/
│   │   └── test_twitch_search.py  # The 6-step E2E test
│   ├── utils/
│   │   └── driver_factory.py      # Chrome + mobile emulation setup
│   └── screenshots/               # Auto-created; stores captured PNGs
│
└── api-automation/                ← Part B: API tests
    ├── conftest.py                 # Shared fixtures (requests.Session, base URL)
    ├── pytest.ini                  # pytest config
    ├── requirements.txt            # requests, pytest
    └── tests/
        └── test_jsonplaceholder.py # 36 parametrised test cases
```

---

## Part A — UI Automation (Twitch)

### Test Case

| # | Step | Description |
|---|------|-------------|
| 1 | Open Twitch | Navigate to `https://www.twitch.tv` |
| 2 | Click Search | Tap the search icon in the mobile header |
| 3 | Type query | Enter **"StarCraft II"** in the search box |
| 4 | Scroll | Scroll down **2 times** to load more results |
| 5 | Select streamer | Click the first visible streamer card |
| 6 | Screenshot | Wait for the page to load, dismiss any modal/pop-up, take a screenshot |

### Design Decisions

- **Chrome Mobile Emulation** — `DriverFactory` configures Chrome to behave as a 390×844 mobile device with a matching user-agent. This is the single place to change device settings; the rest of the framework is device-agnostic.
- **Page Object Model (POM)** — Each page of the website is a Python class. Tests only call high-level methods (`home.open()`, `search.scroll_results(2)`). Raw Selenium is never used in test files.
- **Explicit waits only** — All element lookups use `WebDriverWait`. No `time.sleep()` except for brief post-scroll render pauses.
- **Best-effort modal handling** — `StreamerPage.handle_modals()` silently attempts to dismiss cookie banners, mature-content gates, ad overlays, and generic close buttons. Missing elements are skipped without failing the test.

### Running

```bash
cd twitch-ui-automation
pip install -r requirements.txt
pytest -v                                              # visible browser
pytest -v --headless                                   # no browser window
pytest -v --html=reports/report.html --self-contained-html   # HTML report
```

> **Note:** Requires an unrestricted network connection to reach twitch.tv. Corporate proxies that block the site will cause an SSL handshake error.

### Demo

> Record a GIF of the test running locally (e.g. with ShareX or LICEcap) and drop it here.

![Twitch UI test demo](twitch-ui-automation/demo.gif)

---

## Part B — API Automation (JSONPlaceholder)

**API chosen:** [JSONPlaceholder](https://jsonplaceholder.typicode.com) — a free, public REST API listed in [public-apis/public-apis](https://github.com/public-apis/public-apis).

**Why JSONPlaceholder?**
- No API key or account required — zero setup friction
- Reliably hosted; suitable for CI/CD pipelines
- Supports full CRUD (GET / POST / PUT / DELETE)
- Returns predictable, schema-stable JSON responses

### Test Cases

| ID | Class | Description | Validation | Why |
|----|-------|-------------|------------|-----|
| TC-01a | `TestGetAllPosts` | GET /posts → HTTP 200 + `application/json` | Status code + Content-Type header | Confirms endpoint is healthy and serving JSON |
| TC-01b | `TestGetAllPosts` | GET /posts → exactly 100 items | `len(list) == 100` | Detects silent data truncation or duplication |
| TC-01c | `TestGetAllPosts` | Every post has the correct fields and types | Schema assertion on each item | Catches breaking field renames or type changes |
| TC-02a | `TestGetSinglePost` *(×3)* | GET /posts/1, /50, /100 → HTTP 200 | Status code | Boundary + mid-range coverage of valid IDs |
| TC-02b | `TestGetSinglePost` *(×3)* | Echoed `id` matches the requested ID | `post["id"] == post_id` | Detects routing bugs |
| TC-02c | `TestGetSinglePost` *(×3)* | Single post conforms to schema | Schema assertion | Ensures schema consistency across endpoints |
| TC-03a | `TestGetInvalidPost` *(×3)* | GET /posts/0, /-1, /9999 → HTTP 404 | Status code | Confirms proper error handling |
| TC-03b | `TestGetInvalidPost` *(×3)* | 404 body is `{}` | `body == {}` | Validates the API error contract |
| TC-04a | `TestCreatePost` | POST /posts → HTTP 201 | Status code | Confirms correct HTTP semantics for creation |
| TC-04b | `TestCreatePost` | Response echoes back `title`, `body`, `userId` | Field equality | Ensures server stored the submitted values |
| TC-04c | `TestCreatePost` | Response contains an integer `id` | Type check | Confirms server generated a new resource ID |
| TC-05a | `TestFilterPostsByUser` *(×3)* | GET /posts?userId=1,3,7 → only that user's posts | `post["userId"] == user_id` per item | Validates filter is applied correctly |
| TC-05b | `TestFilterPostsByUser` *(×3)* | Each user filter returns exactly 10 posts | `len(posts) == 10` | Detects pagination or off-by-one bugs |
| TC-06a | `TestGetUser` *(×3)* | GET /users/1,5,10 → all required fields present | Set difference check | Guards against schema drift |
| TC-06b | `TestGetUser` *(×3)* | User `email` is a valid format | `@` + domain present | Ensures data quality of a critical field |
| TC-06c | `TestGetUser` *(×3)* | Echoed `id` matches requested user ID | Equality assertion | Prevents routing bugs on `/users` |

> *(×3)* = parametrised — runs once per value in `[1, 50, 100]` / `[0, -1, 9999]` / `[1, 3, 7]` / `[1, 5, 10]` → **36 total test cases** from 16 functions.

### Validation Approach

| Validation | Rationale |
|------------|-----------|
| HTTP status code | The primary REST contract. Wrong codes break consumers' control flow. |
| Content-Type header | Ensures parseable JSON is returned, not an HTML error page. |
| Collection size | Detects silent truncation or duplication invisible to status-code-only checks. |
| Schema assertion | Field-level checks catch breaking changes before they reach consumers. |
| ID echo check | Cheap guard against routing bugs where the wrong record is returned. |
| `pytest.mark.parametrize` | Reduces code ~70% while keeping each case independently reportable. |

### Running

```bash
cd api-automation
pip install -r requirements.txt
pytest -v                                               # run all 36 tests
pytest -v --html=reports/report.html --self-contained-html   # HTML report
pytest tests/test_jsonplaceholder.py::TestCreatePost -v      # single class
```

### Demo

> Record a GIF of the API tests running and drop it here.

![API test demo](api-automation/demo.gif)

---

## Evaluation Criteria Addressed

| Criterion | How it is met |
|-----------|--------------|
| **Attention to detail** | All 6 UI steps implemented exactly; API validates status, headers, schema, IDs, types, and error contracts |
| **Problem-solving** | Modal handling is best-effort with multiple fallback locators; mobile emulation is isolated to a single factory class |
| **Test flakiness / reliability** | Explicit waits only; session-scoped fixtures avoid repeated setup overhead; parametrize ensures independent pass/fail per case |
| **Coding standards** | POM pattern, single-responsibility classes, locators never in test files, reusable schema helper |
| **Testing approach** | Boundary values (1, 50, 100), negative cases (0, -1, 9999), CRUD coverage, filter validation, schema checks |
| **Scalability** | Adding a new page = add one class in `pages/`; adding an API group = add one class in the test file; device/browser config is in one place |
