"""Selenium WebDriver (Python + Pytest) UI Tests for The Internet (https://the-internet.herokuapp.com)."""

from __future__ import annotations

import time
from typing import Any
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "https://the-internet.herokuapp.com"


def test_internet_checkboxes_toggle(driver: webdriver.Chrome, report_entry: dict[str, Any]) -> None:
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

    wait = WebDriverWait(driver, 15)
    start = time.perf_counter()

    driver.get(target_url)
    heading = wait.until(EC.visibility_of_element_located((By.TAG_NAME, "h3"))).text
    assert heading == "Checkboxes"

    checkboxes = driver.find_elements(By.CSS_SELECTOR, "#checkboxes input[type='checkbox']")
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
        "heading": heading,
        "final_checkbox_1_checked": cb1.is_selected(),
        "final_checkbox_2_checked": cb2.is_selected(),
    }


def test_internet_dynamic_loading(driver: webdriver.Chrome, report_entry: dict[str, Any]) -> None:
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
                "Clicks Start on /dynamic_loading/2 and uses Selenium WebDriverWait to verify "
                "that the asynchronously rendered 'Hello World!' heading becomes visible."
            ),
            "why_important": (
                "Demonstrates explicit wait synchronization for asynchronous UI rendering without brittle sleeps."
            ),
        }
    )

    wait = WebDriverWait(driver, 20)
    start = time.perf_counter()

    driver.get(target_url)
    heading = wait.until(EC.visibility_of_element_located((By.TAG_NAME, "h3"))).text
    assert "Dynamically Loaded Page Elements" in heading

    driver.find_element(By.CSS_SELECTOR, "#start button").click()
    finish_el = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#finish h4")))
    finish_text = finish_el.text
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


def test_internet_invalid_login_rejection(driver: webdriver.Chrome, report_entry: dict[str, Any]) -> None:
    """TC-06: Verify invalid credentials on /login are rejected with an error flash banner."""
    target_url = f"{BASE_URL}/login"
    report_entry.update(
        {
            "test_id": "TC-06",
            "name": "The Internet — Invalid Form Authentication Rejection",
            "short_name": "The Internet Invalid Login",
            "site_name": "The Internet",
            "base_url": BASE_URL,
            "url": target_url,
            "category": "NEGATIVE",
            "description": (
                "Submits invalid username and password credentials on /login and confirms the user "
                "remains on the login page while displaying the expected error flash banner."
            ),
            "why_important": (
                "Confirms server-side credential rejection and clear error feedback against unauthorized login attempts."
            ),
        }
    )

    wait = WebDriverWait(driver, 15)
    start = time.perf_counter()

    driver.get(target_url)
    heading = wait.until(EC.visibility_of_element_located((By.TAG_NAME, "h2"))).text
    assert heading == "Login Page"

    driver.find_element(By.ID, "username").send_keys("invalid_user")
    driver.find_element(By.ID, "password").send_keys("wrong_password")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    flash_el = wait.until(EC.visibility_of_element_located((By.ID, "flash")))
    assert driver.current_url == target_url
    flash_classes = flash_el.get_attribute("class") or ""
    flash_text = flash_el.text.strip()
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
