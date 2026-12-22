"""Selenium WebDriver Page Object Models for The Internet (https://the-internet.herokuapp.com)."""

from __future__ import annotations

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "https://the-internet.herokuapp.com"


class CheckboxesPage:
    URL = f"{BASE_URL}/checkboxes"

    def __init__(self, driver: webdriver.Chrome, timeout: int = 15) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self) -> str:
        self.driver.get(self.URL)
        return self.wait.until(EC.visibility_of_element_located((By.TAG_NAME, "h3"))).text

    def get_checkboxes(self):
        return self.driver.find_elements(By.CSS_SELECTOR, "#checkboxes input[type='checkbox']")


class DynamicLoadingPage:
    URL = f"{BASE_URL}/dynamic_loading/2"

    def __init__(self, driver: webdriver.Chrome, timeout: int = 20) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self) -> str:
        self.driver.get(self.URL)
        return self.wait.until(EC.visibility_of_element_located((By.TAG_NAME, "h3"))).text

    def trigger_and_wait_for_text(self) -> str:
        self.driver.find_element(By.CSS_SELECTOR, "#start button").click()
        return self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#finish h4"))).text


class FormAuthPage:
    URL = f"{BASE_URL}/login"

    def __init__(self, driver: webdriver.Chrome, timeout: int = 15) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self) -> str:
        self.driver.get(self.URL)
        return self.wait.until(EC.visibility_of_element_located((By.TAG_NAME, "h2"))).text

    def submit_credentials(self, user: str, pwd: str) -> None:
        self.wait.until(EC.visibility_of_element_located((By.ID, "username"))).send_keys(user)
        self.driver.find_element(By.ID, "password").send_keys(pwd)
        self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    def get_flash_info(self) -> tuple[str, str]:
        flash = self.wait.until(EC.visibility_of_element_located((By.ID, "flash")))
        return flash.get_attribute("class") or "", flash.text.strip()
