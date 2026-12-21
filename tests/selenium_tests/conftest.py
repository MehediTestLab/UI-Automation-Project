"""Pytest configuration for Selenium WebDriver UI tests and Graphical HTML Report generation."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any, Generator
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from reporting.report_generator import generate_html_report

REPORT_DIR = PROJECT_ROOT / "reports" / "selenium-report"
REPORT_HTML = REPORT_DIR / "ui_test_report.html"
REPORT_JSON = REPORT_DIR / "results.json"

_COLLECTED_RESULTS: list[dict[str, Any]] = []


@pytest.fixture
def driver() -> Generator[webdriver.Chrome, None, None]:
    """Creates a clean Chrome WebDriver instance (headless by default; set HEADED=1 to show browser)."""
    options = Options()
    if os.environ.get("HEADED", "0") != "1":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,900")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(2)
    yield browser
    browser.quit()


@pytest.fixture
def report_entry(request: pytest.FixtureRequest) -> dict[str, Any]:
    """Structured UI test telemetry attached to each Selenium test case."""
    mode = "Headed" if os.environ.get("HEADED", "0") == "1" else "Headless"
    entry: dict[str, Any] = {
        "test_id": "",
        "name": request.node.name,
        "short_name": request.node.name,
        "site_name": "",
        "base_url": "",
        "url": "",
        "category": "UI FLOW",
        "browser": f"Chrome {mode} (Selenium 4 WebDriver)",
        "duration_ms": 0.0,
        "description": "",
        "why_important": "",
        "assertions": [],
        "evidence": None,
        "status": "passed",
        "error_message": "",
    }
    request.node._ui_report_entry = entry  # type: ignore[attr-defined]
    return entry


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo[Any]):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        entry: dict[str, Any] = getattr(item, "_ui_report_entry", None) or {
            "test_id": item.name,
            "name": item.name,
            "short_name": item.name,
            "site_name": "Unknown",
            "base_url": "",
            "url": "",
            "category": "UI FLOW",
            "browser": "Chrome Headless (Selenium 4 WebDriver)",
            "duration_ms": round(rep.duration * 1000, 1),
            "description": "",
            "why_important": "",
            "assertions": [],
            "evidence": None,
        }
        if not entry.get("duration_ms"):
            entry["duration_ms"] = round(rep.duration * 1000, 1)
        if rep.passed:
            entry["status"] = "passed"
            entry["error_message"] = ""
        else:
            entry["status"] = "failed"
            entry["error_message"] = str(rep.longrepr)
        _COLLECTED_RESULTS.append(entry)


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    if not _COLLECTED_RESULTS:
        return
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_JSON.write_text(json.dumps(_COLLECTED_RESULTS, indent=2, ensure_ascii=False), encoding="utf-8")
    generate_html_report(
        results=_COLLECTED_RESULTS,
        output_path=REPORT_HTML,
        framework="Selenium WebDriver + Pytest (Python)",
        title="UI Automation Graphical Report — Selenium (Python)",
    )
    print(f"\n[REPORT] Selenium Graphical HTML report generated: {REPORT_HTML}")
