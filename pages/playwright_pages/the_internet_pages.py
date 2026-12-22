"""Playwright Page Object Models for The Internet (https://the-internet.herokuapp.com)."""

from __future__ import annotations

from playwright.sync_api import Page, expect

BASE_URL = "https://the-internet.herokuapp.com"


class CheckboxesPage:
    URL = f"{BASE_URL}/checkboxes"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.heading = page.locator("h3")
        self.checkboxes = page.locator("#checkboxes input[type='checkbox']")

    def open(self) -> str:
        self.page.goto(self.URL, wait_until="domcontentloaded")
        return self.heading.inner_text()

    @property
    def first(self):
        return self.checkboxes.nth(0)

    @property
    def second(self):
        return self.checkboxes.nth(1)


class DynamicLoadingPage:
    URL = f"{BASE_URL}/dynamic_loading/2"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.heading = page.locator("h3")
        self.start_button = page.locator("#start button")
        self.finish_heading = page.locator("#finish h4")

    def open(self) -> str:
        self.page.goto(self.URL, wait_until="domcontentloaded")
        return self.heading.inner_text()

    def trigger_and_wait_for_text(self, timeout_ms: int = 15000) -> str:
        self.start_button.click()
        expect(self.finish_heading).to_be_visible(timeout=timeout_ms)
        return self.finish_heading.inner_text()


class FormAuthPage:
    URL = f"{BASE_URL}/login"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.heading = page.locator("h2")
        self.username = page.locator("#username")
        self.password = page.locator("#password")
        self.submit_button = page.locator("button[type='submit']")
        self.flash = page.locator("#flash")

    def open(self) -> str:
        self.page.goto(self.URL, wait_until="domcontentloaded")
        return self.heading.inner_text()

    def submit_credentials(self, user: str, pwd: str) -> None:
        self.username.fill(user)
        self.password.fill(pwd)
        with self.page.expect_navigation(wait_until="domcontentloaded", timeout=15000):
            self.submit_button.click()

    def get_flash_info(self) -> tuple[str, str]:
        expect(self.flash).to_be_visible(timeout=15000)
        classes = self.flash.get_attribute("class") or ""
        text = self.flash.inner_text().strip()
        return classes, text
