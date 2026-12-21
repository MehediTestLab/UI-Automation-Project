"""Playwright (Python) UI Tests for The Internet (https://the-internet.herokuapp.com)."""

from __future__ import annotations

import time
from typing import Any
from playwright.sync_api import Page, expect

BASE_URL = "https://the-internet.herokuapp.com"


def test_internet_checkboxes_toggle(page: Page, report_entry: dict[str, Any]) -> None:
    """TC-03: Verify checkbox initial states and toggle behavior on /checkboxes."""
    target_url = f"{BASE_URL}/checkboxes"
    report_entry.update(
        {
            "test_id": "TC-03",
            "name": "The Internet — Checkboxes State Toggle",
            "short_name": "The Internet Checkboxes",
            "site_name": "The Internet",
            "base_url": BASE_URL,
            "url": target_url,
            "category": "UI CONTROLS",
            "description": (
                "Navigates to /checkboxes, verifies default states (unchecked, checked), "
                "toggles both controls, and confirms updated DOM states."
            ),
            "why_important": (
                "Verifies interactive form input handling and reliable DOM state assertions."
            ),
        }
    )

    start = time.perf_counter()
    page.goto(target_url, wait_until="domcontentloaded")
    heading = page.locator("h3").inner_text()
    assert heading == "Checkboxes"

    cb1 = page.locator("#checkboxes input[type='checkbox']").nth(0)
    cb2 = page.locator("#checkboxes input[type='checkbox']").nth(1)

    expect(cb1).not_to_be_checked()
    expect(cb2).to_be_checked()

    cb1.check()
    cb2.uncheck()

    expect(cb1).to_be_checked()
    expect(cb2).not_to_be_checked()

    report_entry["duration_ms"] = round((time.perf_counter() - start) * 1000, 1)
    report_entry["assertions"] = [
        {"label": "Page heading equals 'Checkboxes'", "passed": True},
        {"label": "Initial state: Checkbox 1 unchecked, Checkbox 2 checked", "passed": True},
        {"label": "After toggle: Checkbox 1 checked, Checkbox 2 unchecked", "passed": True},
    ]
    report_entry["evidence"] = {
        "heading": heading,
        "final_checkbox_1_checked": cb1.is_checked(),
        "final_checkbox_2_checked": cb2.is_checked(),
    }


def test_internet_dynamic_loading(page: Page, report_entry: dict[str, Any]) -> None:
    """TC-04: Verify asynchronous dynamic element rendering on /dynamic_loading/2."""
    target_url = f"{BASE_URL}/dynamic_loading/2"
    report_entry.update(
        {
            "test_id": "TC-04",
            "name": "The Internet — Dynamic Loading Async Element",
            "short_name": "The Internet Dynamic Load",
            "site_name": "The Internet",
            "base_url": BASE_URL,
            "url": target_url,
            "category": "DYNAMIC UI",
            "description": (
                "Clicks Start on /dynamic_loading/2 and uses auto-waiting assertions to verify "
                "that the asynchronously rendered 'Hello World!' heading becomes visible."
            ),
            "why_important": (
                "Demonstrates flake-free asynchronous UI synchronization without hardcoded sleep delays."
            ),
        }
    )

    start = time.perf_counter()
    page.goto(target_url, wait_until="domcontentloaded")
    heading = page.locator("h3").inner_text()
    assert "Dynamically Loaded Page Elements" in heading

    page.locator("#start button").click()
    finish_heading = page.locator("#finish h4")
    expect(finish_heading).to_be_visible(timeout=15000)
    finish_text = finish_heading.inner_text()
    assert finish_text == "Hello World!"

    report_entry["duration_ms"] = round((time.perf_counter() - start) * 1000, 1)
    report_entry["assertions"] = [
        {"label": "Dynamic Loading page heading verified", "passed": True},
        {"label": "Clicked 'Start' to trigger async rendering", "passed": True},
        {"label": "Rendered element #finish h4 equals 'Hello World!'", "passed": True},
    ]
    report_entry["evidence"] = {
        "heading": heading,
        "rendered_text": finish_text,
    }
