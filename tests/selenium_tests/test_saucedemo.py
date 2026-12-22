"""Selenium WebDriver (Python + Pytest) UI Tests for SauceDemo using Page Object Model (POM)."""

from __future__ import annotations

import time
from typing import Any
from selenium import webdriver

from pages.selenium_pages.saucedemo_pages import (
    SauceDemoCartPage,
    SauceDemoCheckoutPage,
    SauceDemoInventoryPage,
    SauceDemoLoginPage,
)

BASE_URL = SauceDemoLoginPage.BASE_URL


def test_saucedemo_login_and_add_to_cart(driver: webdriver.Chrome, report_entry: dict[str, Any]) -> None:
    """TC-01: Verify standard user login and adding Sauce Labs Backpack to the cart (POM)."""
    report_entry.update(
        {
            "test_id": "TC-01",
            "name": "SauceDemo — Standard User Login & Add to Cart (POM)",
            "short_name": "SauceDemo Login & Cart",
            "site_name": "SauceDemo",
            "base_url": BASE_URL,
            "url": BASE_URL,
            "category": "E-COMMERCE",
            "description": (
                "Uses Selenium Page Object Model classes (LoginPage -> InventoryPage -> CartPage) to log in "
                "with standard_user, add 'Sauce Labs Backpack' to cart, and verify badge and item."
            ),
            "why_important": (
                "Validates the core revenue-critical authentication and add-to-cart e-commerce journey "
                "using maintainable Page Object Model abstraction."
            ),
        }
    )

    login_page = SauceDemoLoginPage(driver)
    inventory_page = SauceDemoInventoryPage(driver)
    cart_page = SauceDemoCartPage(driver)

    start = time.perf_counter()
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    title_text = inventory_page.assert_loaded()
    inventory_page.add_item_by_slug("sauce-labs-backpack")
    badge_text = inventory_page.get_cart_badge_count()
    assert badge_text == "1"

    inventory_page.open_cart()
    cart_page.assert_loaded()
    items = cart_page.get_item_names()
    assert items == ["Sauce Labs Backpack"]

    report_entry["duration_ms"] = round((time.perf_counter() - start) * 1000, 1)
    report_entry["assertions"] = [
        {"label": "Redirected to /inventory.html after login", "passed": True},
        {"label": "Inventory page heading equals 'Products'", "passed": True},
        {"label": "Shopping cart badge updates to '1'", "passed": True},
        {"label": "Cart page contains 'Sauce Labs Backpack'", "passed": True},
    ]
    report_entry["evidence"] = {
        "architecture": "Page Object Model (POM)",
        "final_url": driver.current_url,
        "inventory_heading": title_text,
        "cart_badge": badge_text,
        "cart_items": items,
    }


def test_saucedemo_locked_out_user_error(driver: webdriver.Chrome, report_entry: dict[str, Any]) -> None:
    """TC-02: Verify locked_out_user is blocked with an explicit error banner (POM)."""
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
                "Attempts to authenticate with locked_out_user via SauceDemoLoginPage and confirms access "
                "is denied while displaying the expected account lock error message."
            ),
            "why_important": (
                "Confirms access-control enforcement and clear user-facing error handling for suspended accounts."
            ),
        }
    )

    login_page = SauceDemoLoginPage(driver)
    start = time.perf_counter()
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")

    error_text = login_page.get_error_text()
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
    """TC-05: Verify unauthenticated direct navigation to /inventory.html is blocked (POM)."""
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

    login_page = SauceDemoLoginPage(driver)
    start = time.perf_counter()
    login_page.open_protected_inventory()

    error_text = login_page.get_error_text()
    assert driver.current_url == BASE_URL
    assert "You can only access '/inventory.html' when you are logged in." in error_text
    assert login_page.is_login_button_visible()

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


def test_saucedemo_e2e_checkout_and_price_math(driver: webdriver.Chrome, report_entry: dict[str, Any]) -> None:
    """TC-07: Full E2E multi-item checkout flow with exact Subtotal + Tax = Grand Total math (POM)."""
    report_entry.update(
        {
            "test_id": "TC-07",
            "name": "SauceDemo — Multi-Item E2E Checkout & Price Calculation (POM)",
            "short_name": "SauceDemo E2E Checkout",
            "site_name": "SauceDemo",
            "base_url": BASE_URL,
            "url": f"{BASE_URL}checkout-complete.html",
            "category": "E-COMMERCE",
            "description": (
                "Executes full E2E checkout via Selenium POM (Login -> Add 2 items -> Cart -> Checkout Info -> "
                "Price/Tax calculation validation -> Order Confirmation)."
            ),
            "why_important": (
                "Verifies revenue-critical checkout arithmetic (Item Total + Tax = Grand Total) and "
                "end-to-end transaction completion across 4 Page Objects."
            ),
        }
    )

    login_page = SauceDemoLoginPage(driver)
    inventory_page = SauceDemoInventoryPage(driver)
    cart_page = SauceDemoCartPage(driver)
    checkout_page = SauceDemoCheckoutPage(driver)

    start = time.perf_counter()
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory_page.assert_loaded()

    inventory_page.add_item_by_slug("sauce-labs-backpack")
    inventory_page.add_item_by_slug("sauce-labs-bike-light")
    badge = inventory_page.get_cart_badge_count()
    assert badge == "2"

    inventory_page.open_cart()
    cart_page.assert_loaded()
    cart_items = cart_page.get_item_names()
    assert cart_items == ["Sauce Labs Backpack", "Sauce Labs Bike Light"]

    cart_page.proceed_to_checkout()
    checkout_page.fill_customer_info("Alex", "QA-Analyst", "20170")

    totals = checkout_page.read_price_summary()
    expected_subtotal = 39.98
    assert totals["item_total"] == expected_subtotal
    assert totals["tax"] > 0
    assert round(totals["item_total"] + totals["tax"], 2) == totals["grand_total"]

    confirmation = checkout_page.finish_order()
    assert confirmation == "Thank you for your order!"

    report_entry["duration_ms"] = round((time.perf_counter() - start) * 1000, 1)
    report_entry["assertions"] = [
        {"label": "Cart badge updates to '2' after adding Backpack & Bike Light", "passed": True},
        {"label": "Item subtotal equals exact sum $39.98 ($29.99 + $9.99)", "passed": True},
        {"label": f"Calculated total matches Item Total + Tax (${totals['grand_total']:.2f})", "passed": True},
        {"label": "Order completes with confirmation 'Thank you for your order!'", "passed": True},
    ]
    report_entry["evidence"] = {
        "architecture": "Page Object Model (4 Page Objects)",
        "cart_items": cart_items,
        "item_total_usd": totals["item_total"],
        "tax_usd": totals["tax"],
        "grand_total_usd": totals["grand_total"],
        "confirmation_header": confirmation,
    }
