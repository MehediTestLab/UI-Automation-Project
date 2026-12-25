# UI Automation Testing Project (Playwright, Selenium & Robot Framework — Python)

A 100% Python, free & open-source automated UI testing suite covering three public practice websites — **SauceDemo**, **The Internet**, and **DemoQA** — implemented side-by-side across **three independent UI testing frameworks**:

1. **Playwright + Pytest** (`tests/playwright_tests/`)
2. **Selenium WebDriver + Pytest** (`tests/selenium_tests/`)
3. **Robot Framework + SeleniumLibrary** (`tests/robot_tests/`)

Each framework uses a clean **Page Object Model (POM)** architecture (`pages/` classes for Playwright & Selenium, `resources/*.resource` for Robot Framework), executes 9 mirrored end-to-end UI test cases (positive, E2E, forms, tables, and negative security/validation tests), plus an automated **Section 508 / WCAG 2.1 AA Accessibility Audit (`TC-08`)** via Playwright + `axe-core` — automatically generating offline-ready **Executive Dark (`#0f172a`) Graphical HTML Reports** with KPI cards, Pass/Fail SVG Donut chart, Execution Time Bar chart, per-website health cards, interactive filters, and Print / Save as PDF support.

> **Working Preference Note:** All three frameworks live inside a single Python virtual environment (`.venv`). All tests are executed manually on demand — no automated cron jobs or background schedules are configured.

---

## Target Websites (Free & Open-Source Public Practice Sandboxes)

1. **SauceDemo (Swag Labs):** [https://www.saucedemo.com/](https://www.saucedemo.com/)
2. **The Internet (Herokuapp):** [https://the-internet.herokuapp.com/](https://the-internet.herokuapp.com/)
3. **DemoQA (ToolsQA):** [https://demoqa.com/](https://demoqa.com/)

---

## Tools & Technologies (100% Free & Open-Source)

| Tool / Library | License | Purpose |
| :--- | :--- | :--- |
| **Playwright (`playwright` + `pytest-playwright`)** | Apache-2.0 | Fast, modern browser automation with built-in auto-waiting and strict assertions. |
| **Deque axe-core (`axe-playwright-python`)** | MIT / MPL-2.0 | Automated Section 508 / WCAG 2.1 Level A & AA accessibility scanning inside Playwright. |
| **Selenium (`selenium` + `pytest`)** | Apache-2.0 / MIT | Industry-standard WebDriver automation using Selenium 4's built-in Selenium Manager. |
| **Robot Framework (`robotframework` + `robotframework-seleniumlibrary`)** | Apache-2.0 | Keyword-driven UI automation with readable `.robot` test cases plus built-in `report.html` and `log.html`. |
| **Jinja2 (`jinja2`)** | BSD-3-Clause | Renders self-contained, offline Graphical HTML Dashboards (`reporting/report_generator.py`). |

---

## Project Structure

```text
Automation Test/
├── pages/
│   ├── playwright_pages/                # Playwright Page Object Model classes
│   │   ├── demoqa_pages.py              # Practice Form & Web Tables Page Objects
│   │   ├── saucedemo_pages.py           # Login, Inventory, Cart & Checkout Page Objects
│   │   └── the_internet_pages.py        # Checkboxes, Dynamic Loading & Form Auth Page Objects
│   └── selenium_pages/                  # Selenium Page Object Model classes
│       ├── demoqa_pages.py
│       ├── saucedemo_pages.py
│       └── the_internet_pages.py
├── resources/                           # Robot Framework POM Resource files
│   ├── demoqa_page.resource
│   ├── saucedemo_page.resource
│   └── the_internet_page.resource
├── reporting/
│   ├── __init__.py
│   ├── report_generator.py              # Shared Executive Dark HTML Dashboard generator
│   └── robot_listener.py                # Robot Framework v3 Listener for Graphical HTML Dashboard
├── scripts/
│   └── generate_suite_reports.py        # Generates Master Hub (reports/index.html) + Suites 01-04 reports
├── tests/
│   ├── playwright_tests/                # Framework 1: Playwright + Pytest (Python)
│   │   ├── conftest.py
│   │   ├── test_demoqa.py               # TC-09 (Practice Form) & TC-10 (Web Tables CRUD)
│   │   ├── test_saucedemo.py            # TC-01, TC-02, TC-05 & TC-07 (E2E Checkout)
│   │   ├── test_the_internet.py         # TC-03, TC-04 & TC-06
│   │   └── test_accessibility.py        # TC-08 (Section 508 / WCAG 2.1 AA axe-core Audit)
│   ├── selenium_tests/                  # Framework 2: Selenium WebDriver + Pytest (Python)
│   │   ├── conftest.py
│   │   ├── test_demoqa.py               # TC-09 (Practice Form) & TC-10 (Web Tables CRUD)
│   │   ├── test_saucedemo.py            # TC-01, TC-02, TC-05 & TC-07 (E2E Checkout)
│   │   └── test_the_internet.py         # TC-03, TC-04 & TC-06
│   └── robot_tests/                     # Framework 3: Robot Framework + SeleniumLibrary (Python)
│       ├── demoqa.robot                 # TC-09 (Practice Form) & TC-10 (Web Tables CRUD)
│       ├── saucedemo.robot              # TC-01, TC-02, TC-05 & TC-07 (E2E Checkout)
│       └── the_internet.robot           # TC-03, TC-04 & TC-06
├── reports/
│   ├── index.html                       # Master UI Automation Portfolio Hub (Suites 01-04 · S01-TC01..S04-TC02)
│   ├── suite01_saucedemo_report.html    # Suite 01: SauceDemo E-Commerce & Auth (S01-TC01..04 · 3-Framework Parity)
│   ├── suite02_the_internet_report.html # Suite 02: The Internet Interactive & Async (S02-TC01..03 · 3-Framework Parity)
│   ├── suite03_accessibility_report.html# Suite 03: Section 508 / WCAG 2.1 AA axe-core Audit (S03-TC01..02)
│   ├── suite04_demoqa_report.html       # Suite 04: DemoQA Practice Form & Web Tables CRUD (S04-TC01..02 · 3-Framework Parity)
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

## Suite-Scoped Portfolio Hub (4 Suites · 11 Unique Test Cases · Zero Duplication)

Open **`reports/index.html`** for the Master UI Automation Hub linking all 4 domain Suites (`S01-TC01`–`S01-TC04` SauceDemo, `S02-TC01`–`S02-TC03` The Internet, `S03-TC01`–`S03-TC02` Section 508 / WCAG 2.1 AA Accessibility, and `S04-TC01`–`S04-TC02` DemoQA Forms & Tables), showing Playwright, Selenium 4, and Robot Framework parity side-by-side. Regenerate anytime via `python scripts/generate_suite_reports.py`.

## Test Cases (28 Automated Executions: 10 Playwright + 9 Selenium + 9 Robot Framework)

| ID | Website | Category | Frameworks | What It Checks | Why It Matters |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | SauceDemo | `E-COMMERCE` | All 3 (POM) | Logs in as `standard_user`, verifies `/inventory.html` (`Products`), adds `Sauce Labs Backpack` to cart, checks cart badge `1` and cart contents. | Validates the core revenue-critical login and add-to-cart user journey. |
| **TC-02** | SauceDemo | `NEGATIVE` | All 3 (POM) | Attempts login as `locked_out_user`, verifies access is denied and error banner displays `"Sorry, this user has been locked out."`. | Confirms access-control enforcement and clear user-facing error handling. |
| **TC-03** | The Internet | `UI CONTROLS` | All 3 (POM) | Opens `/checkboxes`, verifies initial states (unchecked, checked), toggles both, and asserts updated DOM states. | Validates interactive form control handling and DOM state transitions. |
| **TC-04** | The Internet | `DYNAMIC UI` | All 3 (POM) | Opens `/dynamic_loading/2`, clicks `Start`, waits for async rendering without hardcoded sleeps, and asserts `"Hello World!"`. | Demonstrates flake-free synchronization for asynchronous UI rendering. |
| **TC-05** | SauceDemo | `NEGATIVE` | All 3 (POM) | Navigates directly to `/inventory.html` without logging in, verifies redirect back to `/` and error banner `"You can only access '/inventory.html' when you are logged in."`. | Verifies route-level access control so protected inventory cannot be bypassed via direct URL. |
| **TC-06** | The Internet | `NEGATIVE` | All 3 (POM) | Submits invalid credentials on `/login`, verifies user stays on `/login` and error flash banner displays `"Your username is invalid!"`. | Confirms server-side credential rejection and clear error feedback against unauthorized login attempts. |
| **TC-07** | SauceDemo | `E-COMMERCE` | All 3 (POM) | Full E2E multi-item checkout (`Backpack` + `Bike Light`) verifying exact `Item Total ($39.98) + Tax = Grand Total` math and `"Thank you for your order!"` confirmation. | Validates revenue-critical checkout arithmetic and full multi-page transaction flow across 4 Page Objects. |
| **TC-08** | The Internet & SauceDemo | `ACCESSIBILITY` | Playwright (`axe-core`) | Automated WCAG 2.0/2.1 Level A & AA (Section 508 aligned) audit across both practice apps, asserting zero violations. | Verifies federal Section 508 / WCAG compliance *(note: automated scans cover ~30–50% of technical rules and complement manual assistive-tech testing)*. |
| **TC-09** | DemoQA | `FORMS` | All 3 (POM) | Submits an empty Practice Form to verify required-field validation (`was-validated`), then fills student details, submits, and validates all fields in the confirmation modal table. | Validates negative client-side required-field constraints and end-to-end form submission across text inputs, radios, checkboxes, and modals. |
| **TC-10** | DemoQA | `TABLES` | All 3 (POM) | Adds a new record in DemoQA Web Tables, filters via search box by email, verifies the row, deletes the record, and confirms original row count restoration. | Verifies dynamic CRUD table operations, modal form persistence, real-time search filtering, and row deletion state consistency. |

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
- **DemoQA (ToolsQA)** — Public UI automation practice platform for forms and dynamic web tables ([demoqa.com](https://demoqa.com/)).
- **Playwright for Python** & **pytest-playwright** (Apache-2.0), **Selenium** (Apache-2.0), **Robot Framework** & **SeleniumLibrary** (Apache-2.0), **Pytest** (MIT), and **Jinja2** (BSD-3-Clause).
