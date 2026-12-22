"""Selenium WebDriver (Python + Pytest) UI Tests for SauceDemo (https://www.saucedemo.com)."""

from __future__ import annotations

import time
from typing import Any
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "https://www.saucedemo.com/"


def test_saucedemo_login_and_add_to_cart(driver: webdriver.Chrome, report_entry: dict[str, Any]) -> None:
    """TC-01: Verify standard user login and adding Sauce Labs Backpack to the cart."""
    report_entry.update(
        {
            "test_id": "TC-01",
            "name": "SauceDemo — Standard User Login & Add to Cart",
            "short_name": "SauceDemo Login & Cart",
            "site_name": "SauceDemo",
            "base_url": BASE_URL,
            "url": BASE_URL,
            "category": "E-COMMERCE",
            "description": (
                "Logs in with standard_user, verifies navigation to the Products inventory page, "
                "adds 'Sauce Labs Backpack' to the shopping cart, and confirms the cart badge and item."
            ),
            "why_important": (
                "Validates the core revenue-critical authentication and add-to-cart e-commerce journey."
            ),
        }
    )

    wait = WebDriverWait(driver, 15)
    start = time.perf_counter()

    driver.get(BASE_URL)
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    wait.until(EC.url_contains("/inventory.html"))
    title_text = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".title"))).text
    assert title_text == "Products"

    driver.find_element(By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']").click()
    badge_text = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".shopping_cart_badge"))).text
    assert badge_text == "1"

    driver.find_element(By.CSS_SELECTOR, ".shopping_cart_link").click()
    wait.until(EC.url_contains("/cart.html"))
    cart_item = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".inventory_item_name"))).text
    assert cart_item == "Sauce Labs Backpack"

    report_entry["duration_ms"] = round((time.perf_counter() - start) * 1000, 1)
    report_entry["assertions"] = [
        {"label": "Redirected to /inventory.html after login", "passed": True},
        {"label": "Inventory page heading equals 'Products'", "passed": True},
        {"label": "Shopping cart badge updates to '1'", "passed": True},
        {"label": "Cart page contains 'Sauce Labs Backpack'", "passed": True},
    ]
    report_entry["evidence"] = {
        "final_url": driver.current_url,
        "inventory_heading": title_text,
        "cart_badge": badge_text,
        "cart_item_name": cart_item,
    }


def test_saucedemo_locked_out_user_error(driver: webdriver.Chrome, report_entry: dict[str, Any]) -> None:
    """TC-02: Verify locked_out_user is blocked with an explicit error banner."""
    report_entry.update(
        {
            "test_id": "TC-02",
            "name": "SauceDemo — Locked-Out User Login Rejection",
            "short_name": "SauceDemo Locked User",
            "site_name": "SauceDemo",
            "base_url": BASE_URL,
            "url": BASE_URL,
            "category": "NEGATIVE",
            "description": (
                "Attempts to authenticate with locked_out_user and confirms access is denied "
                "while displaying the expected account lock error message."
            ),
            "why_important": (
                "Confirms access-control enforcement and clear user-facing error handling for suspended accounts."
            ),
        }
    )

    wait = WebDriverWait(driver, 15)
    start = time.perf_counter()

    driver.get(BASE_URL)
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("locked_out_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    error_el = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']")))
    error_text = error_el.text
    assert "Sorry, this user has been locked out." in error_text
    assert driver.current_url == BASE_URL

    report_entry["duration_ms"] = round((time.perf_counter() - start) * 1000, 1)
    report_entry["assertions"] = [
        {"label": "User remains on login page URL", "passed": True},
        {"label": "Error banner is visible", "passed": True},
        {"label": "Error message explains user is locked out", "passed": True},
    ]
    report_entry["evidence"] = {
        "current_url": driver.current_url,
        "error_banner_text": error_text,
    }


def test_saucedemo_unauthorized_inventory_access(driver: webdriver.Chrome, report_entry: dict[str, Any]) -> None:
    """TC-05: Verify unauthenticated direct navigation to /inventory.html is blocked."""
    protected_url = f"{BASE_URL}inventory.html"
    report_entry.update(
        {
            "test_id": "TC-05",
            "name": "SauceDemo — Unauthorized Direct URL Access Rejection",
            "short_name": "SauceDemo Unauth Access",
            "site_name": "SauceDemo",
            "base_url": BASE_URL,
            "url": protected_url,
            "category": "NEGATIVE",
            "description": (
                "Navigates directly to /inventory.html without logging in and confirms the app "
                "redirects back to the login page with an explicit authentication-required error."
            ),
            "why_important": (
                "Verifies route-level access control so protected product inventory cannot be bypassed via direct URL."
            ),
        }
    )

    wait = WebDriverWait(driver, 15)
    start = time.perf_counter()

    driver.get(protected_url)
    wait.until(EC.url_to_be(BASE_URL))
    error_el = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']")))
    error_text = error_el.text
    assert "You can only access '/inventory.html' when you are logged in." in error_text
    login_btn = wait.until(EC.visibility_of_element_located((By.ID, "login-button")))
    assert login_btn.is_displayed()

    report_entry["duration_ms"] = round((time.perf_counter() - start) * 1000, 1)
    report_entry["assertions"] = [
        {"label": "Direct /inventory.html visit redirects back to login URL", "passed": True},
        {"label": "Authentication-required error banner is visible", "passed": True},
        {"label": "Error explains /inventory.html requires login", "passed": True},
        {"label": "Login button remains visible (inventory not exposed)", "passed": True},
    ]
    report_entry["evidence"] = {
        "requested_url": protected_url,
        "redirected_url": driver.current_url,
        "error_banner_text": error_text,
    }
