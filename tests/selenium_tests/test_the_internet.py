"""Selenium WebDriver (Python + Pytest) UI Tests for The Internet using Page Object Model (POM)."""

from __future__ import annotations

import time
from typing import Any
from selenium import webdriver

from pages.selenium_pages.the_internet_pages import (
    BASE_URL,
    CheckboxesPage,
    DynamicLoadingPage,
    FormAuthPage,
)


def test_internet_checkboxes_toggle(driver: webdriver.Chrome, report_entry: dict[str, Any]) -> None:
    """TC-03: Verify checkbox initial states and toggle behavior on /checkboxes (POM)."""
    cb_page = CheckboxesPage(driver)
    report_entry.update(
        {
            "test_id": "TC-03",
            "name": "The Internet — Checkboxes State Toggle (POM)",
            "short_name": "The Internet Checkboxes",
            "site_name": "The Internet",
            "base_url": BASE_URL,
            "url": cb_page.URL,
            "category": "UI CONTROLS",
            "description": (
                "Navigates to /checkboxes via CheckboxesPage POM, verifies default states (unchecked, checked), "
                "toggles both controls, and confirms updated DOM states."
            ),
            "why_important": (
                "Verifies interactive form input handling and reliable DOM state assertions."
            ),
        }
    )

    start = time.perf_counter()
    heading = cb_page.open()
    assert heading == "Checkboxes"

    checkboxes = cb_page.get_checkboxes()
    assert len(checkboxes) == 2
    cb1, cb2 = checkboxes[0], checkboxes[1]

    assert not cb1.is_selected()
    assert cb2.is_selected()

    cb1.click()
    cb2.click()

    assert cb1.is_selected()
    assert not cb2.is_selected()

    report_entry["duration_ms"] = round((time.perf_counter() - start) * 1000, 1)
    report_entry["assertions"] = [
        {"label": "Page heading equals 'Checkboxes'", "passed": True},
        {"label": "Initial state: Checkbox 1 unchecked, Checkbox 2 checked", "passed": True},
        {"label": "After toggle: Checkbox 1 checked, Checkbox 2 unchecked", "passed": True},
    ]
    report_entry["evidence"] = {
        "architecture": "Page Object Model (POM)",
        "heading": heading,
        "final_checkbox_1_checked": cb1.is_selected(),
        "final_checkbox_2_checked": cb2.is_selected(),
    }


def test_internet_dynamic_loading(driver: webdriver.Chrome, report_entry: dict[str, Any]) -> None:
    """TC-04: Verify asynchronous dynamic element rendering on /dynamic_loading/2 (POM)."""
    dyn_page = DynamicLoadingPage(driver)
    report_entry.update(
        {
            "test_id": "TC-04",
            "name": "The Internet — Dynamic Loading Async Element (POM)",
            "short_name": "The Internet Dynamic Load",
            "site_name": "The Internet",
            "base_url": BASE_URL,
            "url": dyn_page.URL,
            "category": "DYNAMIC UI",
            "description": (
                "Clicks Start on /dynamic_loading/2 via DynamicLoadingPage POM and uses WebDriverWait "
                "to verify the asynchronously rendered 'Hello World!' heading."
            ),
            "why_important": (
                "Demonstrates explicit wait synchronization for asynchronous UI rendering without brittle sleeps."
            ),
        }
    )

    start = time.perf_counter()
    heading = dyn_page.open()
    assert "Dynamically Loaded Page Elements" in heading

    finish_text = dyn_page.trigger_and_wait_for_text()
    assert finish_text == "Hello World!"

    report_entry["duration_ms"] = round((time.perf_counter() - start) * 1000, 1)
    report_entry["assertions"] = [
        {"label": "Dynamic Loading page heading verified", "passed": True},
        {"label": "Clicked 'Start' to trigger async rendering", "passed": True},
        {"label": "Rendered element #finish h4 equals 'Hello World!'", "passed": True},
    ]
    report_entry["evidence"] = {
        "architecture": "Page Object Model (POM)",
        "heading": heading,
        "rendered_text": finish_text,
    }


def test_internet_invalid_login_rejection(driver: webdriver.Chrome, report_entry: dict[str, Any]) -> None:
    """TC-06: Verify invalid credentials on /login are rejected with an error flash banner (POM)."""
    auth_page = FormAuthPage(driver)
    report_entry.update(
        {
            "test_id": "TC-06",
            "name": "The Internet — Invalid Form Authentication Rejection",
            "short_name": "The Internet Invalid Login",
            "site_name": "The Internet",
            "base_url": BASE_URL,
            "url": auth_page.URL,
            "category": "NEGATIVE",
            "description": (
                "Submits invalid username and password credentials on /login via FormAuthPage POM and "
                "confirms the user remains on the login page with the expected error flash banner."
            ),
            "why_important": (
                "Confirms server-side credential rejection and clear error feedback against unauthorized login attempts."
            ),
        }
    )

    start = time.perf_counter()
    heading = auth_page.open()
    assert heading == "Login Page"

    auth_page.submit_credentials("invalid_user", "wrong_password")
    flash_classes, flash_text = auth_page.get_flash_info()
    assert driver.current_url == auth_page.URL
    assert "error" in flash_classes
    assert "Your username is invalid!" in flash_text

    report_entry["duration_ms"] = round((time.perf_counter() - start) * 1000, 1)
    report_entry["assertions"] = [
        {"label": "Login page heading equals 'Login Page'", "passed": True},
        {"label": "User remains on /login after invalid credentials", "passed": True},
        {"label": "Flash banner renders with error CSS class", "passed": True},
        {"label": "Flash message contains 'Your username is invalid!'", "passed": True},
    ]
    report_entry["evidence"] = {
        "heading": heading,
        "final_url": driver.current_url,
        "flash_classes": flash_classes,
        "flash_message": flash_text.splitlines()[0].strip(),
    }
