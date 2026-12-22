# UI Automation Testing Project (Playwright, Selenium & Robot Framework — Python)

A 100% Python, free & open-source automated UI testing suite covering two public practice websites — **SauceDemo** and **The Internet** — implemented side-by-side across **three independent UI testing frameworks**:

1. **Playwright + Pytest** (`tests/playwright_tests/`)
2. **Selenium WebDriver + Pytest** (`tests/selenium_tests/`)
3. **Robot Framework + SeleniumLibrary** (`tests/robot_tests/`)

Each framework runs the same 6 end-to-end UI test cases (3 positive/functional and 3 negative security/validation tests) and automatically generates an offline-ready **Executive Dark (`#0f172a`) Graphical HTML Report** with KPI cards, Pass/Fail SVG Donut chart, Execution Time Bar chart, per-website health cards, interactive filters, and Print / Save as PDF support.

> **Working Preference Note:** All three frameworks live inside a single Python virtual environment (`.venv`). All tests are executed manually on demand — no automated cron jobs or background schedules are configured.

---

## Target Websites (Free & Open-Source Public Practice Sandboxes)

1. **SauceDemo (Swag Labs):** [https://www.saucedemo.com/](https://www.saucedemo.com/)
2. **The Internet (Herokuapp):** [https://the-internet.herokuapp.com/](https://the-internet.herokuapp.com/)

---

## Tools & Technologies (100% Free & Open-Source)

| Tool / Library | License | Purpose |
| :--- | :--- | :--- |
| **Playwright (`playwright` + `pytest-playwright`)** | Apache-2.0 | Fast, modern browser automation with built-in auto-waiting and strict assertions. |
| **Selenium (`selenium` + `pytest`)** | Apache-2.0 / MIT | Industry-standard WebDriver automation using Selenium 4's built-in Selenium Manager. |
| **Robot Framework (`robotframework` + `robotframework-seleniumlibrary`)** | Apache-2.0 | Keyword-driven UI automation with readable `.robot` test cases plus built-in `report.html` and `log.html`. |
| **Jinja2 (`jinja2`)** | BSD-3-Clause | Renders self-contained, offline Graphical HTML Dashboards (`reporting/report_generator.py`). |

---

## Project Structure

```text
Automation Test/
├── reporting/
│   ├── __init__.py
│   ├── report_generator.py              # Shared Executive Dark HTML Dashboard generator
│   └── robot_listener.py                # Robot Framework v3 Listener for Graphical HTML Dashboard
├── tests/
│   ├── playwright_tests/                # Framework 1: Playwright + Pytest (Python)
│   │   ├── conftest.py
│   │   ├── test_saucedemo.py            # TC-01, TC-02 & TC-05
│   │   └── test_the_internet.py         # TC-03, TC-04 & TC-06
│   ├── selenium_tests/                  # Framework 2: Selenium WebDriver + Pytest (Python)
│   │   ├── conftest.py
│   │   ├── test_saucedemo.py            # TC-01, TC-02 & TC-05
│   │   └── test_the_internet.py         # TC-03, TC-04 & TC-06
│   └── robot_tests/                     # Framework 3: Robot Framework + SeleniumLibrary (Python)
│       ├── saucedemo.robot              # TC-01, TC-02 & TC-05
│       └── the_internet.robot           # TC-03, TC-04 & TC-06
├── reports/
│   ├── playwright-report/
│   │   ├── ui_test_report.html          # Playwright Graphical HTML Report
│   │   └── results.json
│   ├── selenium-report/
│   │   ├── ui_test_report.html          # Selenium Graphical HTML Report
│   │   └── results.json
│   └── robot-report/
│       ├── ui_test_report.html          # Robot Graphical HTML Report
│       ├── report.html                  # Robot Built-In Report
│       ├── log.html                     # Robot Built-In Detailed Keyword Log
│       └── results.json
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Test Cases (6 Total — 3 per Website, Mirrored Across All 3 Frameworks)

| ID | Website | Category | What It Checks | Why It Matters |
| :--- | :--- | :--- | :--- | :--- |
| **TC-01** | SauceDemo | `E-COMMERCE` | Logs in as `standard_user`, verifies `/inventory.html` (`Products`), adds `Sauce Labs Backpack` to cart, checks cart badge `1` and cart contents. | Validates the core revenue-critical login and add-to-cart user journey. |
| **TC-02** | SauceDemo | `NEGATIVE` | Attempts login as `locked_out_user`, verifies access is denied and error banner displays `"Sorry, this user has been locked out."`. | Confirms access-control enforcement and clear user-facing error handling. |
| **TC-03** | The Internet | `UI CONTROLS` | Opens `/checkboxes`, verifies initial states (unchecked, checked), toggles both, and asserts updated DOM states. | Validates interactive form control handling and DOM state transitions. |
| **TC-04** | The Internet | `DYNAMIC UI` | Opens `/dynamic_loading/2`, clicks `Start`, waits for async rendering without hardcoded sleeps, and asserts `"Hello World!"`. | Demonstrates flake-free synchronization for asynchronous UI rendering. |
| **TC-05** | SauceDemo | `NEGATIVE` | Navigates directly to `/inventory.html` without logging in, verifies redirect back to `/` and error banner `"You can only access '/inventory.html' when you are logged in."`. | Verifies route-level access control so protected inventory cannot be bypassed via direct URL. |
| **TC-06** | The Internet | `NEGATIVE` | Submits invalid credentials on `/login`, verifies user stays on `/login` and error flash banner displays `"Your username is invalid!"`. | Confirms server-side credential rejection and clear error feedback against unauthorized login attempts. |

---

## Installation Instructions

### Prerequisites
- **Python 3.11+**
- **Google Chrome** (used by Selenium & Robot Framework via Selenium 4's automatic Selenium Manager)
- **Git**

### Setup Virtual Environment & Packages
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\playwright.exe install chromium
```

---

## How to Run Tests Manually

### 1. Run Playwright Suite (Python)
```powershell
# Headless (default)
.\.venv\Scripts\pytest.exe tests\playwright_tests

# Headed (visible browser window)
.\.venv\Scripts\pytest.exe tests\playwright_tests --headed
```

### 2. Run Selenium Suite (Python + Pytest)
```powershell
# Headless (default)
.\.venv\Scripts\pytest.exe tests\selenium_tests

# Headed (visible browser window)
$env:HEADED="1"; .\.venv\Scripts\pytest.exe tests\selenium_tests; Remove-Item Env:\HEADED
```

### 3. Run Robot Framework Suite (Python + SeleniumLibrary)
```powershell
.\.venv\Scripts\robot.exe --listener reporting\robot_listener.py:reports/robot-report --outputdir reports\robot-report tests\robot_tests
```

---

## How to View the Graphical HTML Reports Locally

Double-click any of the generated HTML files to open them directly in Chrome, Edge, or Firefox (100% offline — no local server required):

1. **Playwright Graphical HTML Report:** `reports/playwright-report/ui_test_report.html`
2. **Selenium Graphical HTML Report:** `reports/selenium-report/ui_test_report.html`
3. **Robot Framework Graphical HTML Report:** `reports/robot-report/ui_test_report.html`
4. **Robot Framework Native Report & Keyword Log:** `reports/robot-report/report.html` and `reports/robot-report/log.html`

---

## Attribution & Credits

This project tests publicly available practice sandboxes and uses 100% free, open-source software:

- **SauceDemo (Swag Labs)** — Public UI automation sandbox provided by **Sauce Labs** ([saucelabs/sample-app-web](https://github.com/saucelabs/sample-app-web)).
- **The Internet** — Open-source practice web application originally created by Dave Haeffner and maintained by **Sauce Labs** ([saucelabs/the-internet](https://github.com/saucelabs/the-internet), Apache-2.0).
- **Playwright for Python** & **pytest-playwright** (Apache-2.0), **Selenium** (Apache-2.0), **Robot Framework** & **SeleniumLibrary** (Apache-2.0), **Pytest** (MIT), and **Jinja2** (BSD-3-Clause).
