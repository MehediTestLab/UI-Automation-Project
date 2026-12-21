"""Pytest configuration for Python Playwright UI tests and Graphical HTML Report generation."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any
import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from reporting.report_generator import generate_html_report

REPORT_DIR = PROJECT_ROOT / "reports" / "playwright-report"
REPORT_HTML = REPORT_DIR / "ui_test_report.html"
REPORT_JSON = REPORT_DIR / "results.json"

_COLLECTED_RESULTS: list[dict[str, Any]] = []


@pytest.fixture
def report_entry(request: pytest.FixtureRequest) -> dict[str, Any]:
    """Structured UI test telemetry attached to each Playwright test case."""
    entry: dict[str, Any] = {
        "test_id": "",
        "name": request.node.name,
        "short_name": request.node.name,
        "site_name": "",
        "base_url": "",
        "url": "",
        "category": "UI FLOW",
        "browser": "Chromium Headless (Playwright Python)",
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
            "browser": "Chromium Headless (Playwright Python)",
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
        framework="Playwright + Pytest (Python)",
        title="UI Automation Graphical Report — Playwright (Python)",
    )
    print(f"\n[REPORT] Playwright Graphical HTML report generated: {REPORT_HTML}")
