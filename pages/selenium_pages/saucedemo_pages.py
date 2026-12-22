"""Selenium WebDriver Page Object Models for SauceDemo (https://www.saucedemo.com)."""

from __future__ import annotations

import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def _extract_money(text: str) -> float:
    match = re.search(r"\$([0-9]+(?:\.[0-9]{2})?)", text)
    if not match:
        raise ValueError(f"Could not parse currency value from: {text!r}")
    return float(match.group(1))


class SauceDemoLoginPage:
    BASE_URL = "https://www.saucedemo.com/"

    def __init__(self, driver: webdriver.Chrome, timeout: int = 15) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self) -> None:
        self.driver.get(self.BASE_URL)

    def open_protected_inventory(self) -> None:
        self.driver.get(f"{self.BASE_URL}inventory.html")

    def login(self, username: str, password: str) -> None:
        self.wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()

    def get_error_text(self) -> str:
        return self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))).text

    def is_login_button_visible(self) -> bool:
        return self.wait.until(EC.visibility_of_element_located((By.ID, "login-button"))).is_displayed()


class SauceDemoInventoryPage:
    def __init__(self, driver: webdriver.Chrome, timeout: int = 15) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def assert_loaded(self) -> str:
        self.wait.until(EC.url_contains("/inventory.html"))
        heading = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".title"))).text
        assert heading == "Products"
        return heading

    def add_item_by_slug(self, slug: str) -> None:
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, f"[data-test='add-to-cart-{slug}']"))).click()

    def get_cart_badge_count(self) -> str:
        return self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".shopping_cart_badge"))).text

    def open_cart(self) -> None:
        self.driver.find_element(By.CSS_SELECTOR, ".shopping_cart_link").click()


class SauceDemoCartPage:
    def __init__(self, driver: webdriver.Chrome, timeout: int = 15) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def assert_loaded(self) -> None:
        self.wait.until(EC.url_contains("/cart.html"))
        heading = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".title"))).text
        assert heading == "Your Cart"

    def get_item_names(self) -> list[str]:
        self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".cart_item .inventory_item_name")))
        return [el.text for el in self.driver.find_elements(By.CSS_SELECTOR, ".cart_item .inventory_item_name")]

    def proceed_to_checkout(self) -> None:
        self.wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()


class SauceDemoCheckoutPage:
    def __init__(self, driver: webdriver.Chrome, timeout: int = 15) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def fill_customer_info(self, first: str, last: str, postal: str) -> None:
        self.wait.until(EC.url_contains("/checkout-step-one.html"))
        self.wait.until(EC.visibility_of_element_located((By.ID, "first-name"))).send_keys(first)
        self.driver.find_element(By.ID, "last-name").send_keys(last)
        self.driver.find_element(By.ID, "postal-code").send_keys(postal)
        self.driver.find_element(By.ID, "continue").click()

    def read_price_summary(self) -> dict[str, float]:
        self.wait.until(EC.url_contains("/checkout-step-two.html"))
        item_total = _extract_money(
            self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".summary_subtotal_label"))).text
        )
        tax = _extract_money(self.driver.find_element(By.CSS_SELECTOR, ".summary_tax_label").text)
        grand_total = _extract_money(self.driver.find_element(By.CSS_SELECTOR, ".summary_total_label").text)
        return {"item_total": item_total, "tax": tax, "grand_total": grand_total}

    def finish_order(self) -> str:
        self.driver.find_element(By.ID, "finish").click()
        self.wait.until(EC.url_contains("/checkout-complete.html"))
        return self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".complete-header"))).text
