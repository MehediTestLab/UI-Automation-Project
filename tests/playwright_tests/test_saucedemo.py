"""Playwright (Python) UI Tests for SauceDemo (https://www.saucedemo.com)."""

from __future__ import annotations

import time
from typing import Any
from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com/"


def test_saucedemo_login_and_add_to_cart(page: Page, report_entry: dict[str, Any]) -> None:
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

    start = time.perf_counter()
    page.goto(BASE_URL, wait_until="domcontentloaded")
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    expect(page).to_have_url(f"{BASE_URL}inventory.html")
    title_text = page.locator(".title").inner_text()
    assert title_text == "Products"

    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    badge_text = page.locator(".shopping_cart_badge").inner_text()
    assert badge_text == "1"

    page.locator(".shopping_cart_link").click()
    expect(page).to_have_url(f"{BASE_URL}cart.html")
    expect(page.locator(".title")).to_have_text("Your Cart")
    cart_item_locator = page.locator(".cart_item .inventory_item_name")
    expect(cart_item_locator).to_have_text("Sauce Labs Backpack")
    cart_item = cart_item_locator.inner_text()

    report_entry["duration_ms"] = round((time.perf_counter() - start) * 1000, 1)
    report_entry["assertions"] = [
        {"label": "Redirected to /inventory.html after login", "passed": True},
        {"label": "Inventory page heading equals 'Products'", "passed": True},
        {"label": "Shopping cart badge updates to '1'", "passed": True},
        {"label": "Cart page contains 'Sauce Labs Backpack'", "passed": True},
    ]
    report_entry["evidence"] = {
        "final_url": page.url,
        "inventory_heading": title_text,
        "cart_badge": badge_text,
        "cart_item_name": cart_item,
    }


def test_saucedemo_locked_out_user_error(page: Page, report_entry: dict[str, Any]) -> None:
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

    start = time.perf_counter()
    page.goto(BASE_URL, wait_until="domcontentloaded")
    page.locator("#user-name").fill("locked_out_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    error_locator = page.locator("[data-test='error']")
    expect(error_locator).to_be_visible()
    error_text = error_locator.inner_text()
    assert "Sorry, this user has been locked out." in error_text
    assert page.url == BASE_URL

    report_entry["duration_ms"] = round((time.perf_counter() - start) * 1000, 1)
    report_entry["assertions"] = [
        {"label": "User remains on login page URL", "passed": True},
        {"label": "Error banner is visible", "passed": True},
        {"label": "Error message explains user is locked out", "passed": True},
    ]
    report_entry["evidence"] = {
        "current_url": page.url,
        "error_banner_text": error_text,
    }


def test_saucedemo_unauthorized_inventory_access(page: Page, report_entry: dict[str, Any]) -> None:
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

    start = time.perf_counter()
    page.goto(protected_url, wait_until="domcontentloaded")

    expect(page).to_have_url(BASE_URL)
    error_locator = page.locator("[data-test='error']")
    expect(error_locator).to_be_visible()
    error_text = error_locator.inner_text()
    assert "You can only access '/inventory.html' when you are logged in." in error_text
    expect(page.locator("#login-button")).to_be_visible()

    report_entry["duration_ms"] = round((time.perf_counter() - start) * 1000, 1)
    report_entry["assertions"] = [
        {"label": "Direct /inventory.html visit redirects back to login URL", "passed": True},
        {"label": "Authentication-required error banner is visible", "passed": True},
        {"label": "Error explains /inventory.html requires login", "passed": True},
        {"label": "Login button remains visible (inventory not exposed)", "passed": True},
    ]
    report_entry["evidence"] = {
        "requested_url": protected_url,
        "redirected_url": page.url,
        "error_banner_text": error_text,
    }
