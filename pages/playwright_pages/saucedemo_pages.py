"""Playwright Page Object Models for SauceDemo (https://www.saucedemo.com)."""

from __future__ import annotations

import re
from playwright.sync_api import Locator, Page, expect


def _extract_money(text: str) -> float:
    match = re.search(r"\$([0-9]+(?:\.[0-9]{2})?)", text)
    if not match:
        raise ValueError(f"Could not parse currency value from: {text!r}")
    return float(match.group(1))


class SauceDemoLoginPage:
    BASE_URL = "https://www.saucedemo.com/"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_banner = page.locator("[data-test='error']")

    def open(self) -> None:
        self.page.goto(self.BASE_URL, wait_until="domcontentloaded")

    def open_protected_inventory(self) -> None:
        self.page.goto(f"{self.BASE_URL}inventory.html", wait_until="domcontentloaded")

    def login(self, username: str, password: str) -> None:
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def get_error_text(self) -> str:
        expect(self.error_banner).to_be_visible()
        return self.error_banner.inner_text()


class SauceDemoInventoryPage:
    URL = "https://www.saucedemo.com/inventory.html"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.heading = page.locator(".title")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")

    def assert_loaded(self) -> str:
        expect(self.page).to_have_url(self.URL)
        text = self.heading.inner_text()
        assert text == "Products"
        return text

    def add_item_by_slug(self, slug: str) -> None:
        self.page.locator(f"[data-test='add-to-cart-{slug}']").click()

    def get_cart_badge_count(self) -> str:
        expect(self.cart_badge).to_be_visible()
        return self.cart_badge.inner_text()

    def open_cart(self) -> None:
        self.cart_link.click()


class SauceDemoCartPage:
    URL = "https://www.saucedemo.com/cart.html"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.heading = page.locator(".title")
        self.cart_item_names: Locator = page.locator(".cart_item .inventory_item_name")
        self.checkout_button = page.locator("#checkout")

    def assert_loaded(self) -> None:
        expect(self.page).to_have_url(self.URL)
        expect(self.heading).to_have_text("Your Cart")

    def get_item_names(self) -> list[str]:
        return self.cart_item_names.all_inner_texts()

    def proceed_to_checkout(self) -> None:
        self.checkout_button.click()


class SauceDemoCheckoutPage:
    STEP_ONE_URL = "https://www.saucedemo.com/checkout-step-one.html"
    STEP_TWO_URL = "https://www.saucedemo.com/checkout-step-two.html"
    COMPLETE_URL = "https://www.saucedemo.com/checkout-complete.html"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.postal_code = page.locator("#postal-code")
        self.continue_button = page.locator("#continue")
        self.finish_button = page.locator("#finish")
        self.subtotal_label = page.locator(".summary_subtotal_label")
        self.tax_label = page.locator(".summary_tax_label")
        self.total_label = page.locator(".summary_total_label")
        self.complete_header = page.locator(".complete-header")

    def fill_customer_info(self, first: str, last: str, postal: str) -> None:
        expect(self.page).to_have_url(self.STEP_ONE_URL)
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)
        self.continue_button.click()

    def read_price_summary(self) -> dict[str, float]:
        expect(self.page).to_have_url(self.STEP_TWO_URL)
        item_total = _extract_money(self.subtotal_label.inner_text())
        tax = _extract_money(self.tax_label.inner_text())
        grand_total = _extract_money(self.total_label.inner_text())
        return {"item_total": item_total, "tax": tax, "grand_total": grand_total}

    def finish_order(self) -> str:
        self.finish_button.click()
        expect(self.page).to_have_url(self.COMPLETE_URL)
        expect(self.complete_header).to_be_visible()
        return self.complete_header.inner_text()
