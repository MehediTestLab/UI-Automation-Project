"""Selenium WebDriver Page Object Models for DemoQA (https://demoqa.com)."""

from __future__ import annotations

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "https://demoqa.com"


class DemoQAPracticeFormPage:
    URL = f"{BASE_URL}/automation-practice-form"

    def __init__(self, driver: webdriver.Chrome, timeout: int = 20) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self) -> str:
        self.driver.get(self.URL)
        self.wait.until(EC.visibility_of_element_located((By.ID, "firstName")))
        self._dismiss_overlays()
        return self.driver.find_element(By.TAG_NAME, "h1").text.strip()

    def _dismiss_overlays(self) -> None:
        self.driver.execute_script(
            """
            document.querySelectorAll('#fixedban, footer, iframe[id^="google_ads"]').forEach(el => el.remove());
            """
        )

    def _safe_click(self, locator: tuple[str, str]) -> None:
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def submit(self) -> None:
        self._safe_click((By.ID, "submit"))

    def is_form_validated_with_errors(self) -> tuple[bool, bool]:
        form = self.driver.find_element(By.ID, "userForm")
        form_classes = form.get_attribute("class") or ""
        first_name = self.driver.find_element(By.ID, "firstName")
        first_name_valid = bool(self.driver.execute_script("return arguments[0].checkValidity();", first_name))
        return ("was-validated" in form_classes), (not first_name_valid)

    def is_modal_present(self) -> bool:
        return len(self.driver.find_elements(By.CSS_SELECTOR, ".modal-content")) > 0

    def fill_registration_form(
        self,
        first_name: str,
        last_name: str,
        gender: str,
        mobile: str,
        hobby: str,
        address: str,
        email: str = "",
    ) -> None:
        gender_map = {"Male": "1", "Female": "2", "Other": "3"}
        hobby_map = {"Sports": "1", "Reading": "2", "Music": "3"}

        self.driver.find_element(By.ID, "firstName").send_keys(first_name)
        self.driver.find_element(By.ID, "lastName").send_keys(last_name)
        if email:
            self.driver.find_element(By.ID, "userEmail").send_keys(email)
        self._safe_click((By.CSS_SELECTOR, f"label[for='gender-radio-{gender_map[gender]}']"))
        self.driver.find_element(By.ID, "userNumber").send_keys(mobile)
        self._safe_click((By.CSS_SELECTOR, f"label[for='hobbies-checkbox-{hobby_map[hobby]}']"))
        self.driver.find_element(By.ID, "currentAddress").send_keys(address)

    def read_submission_modal(self) -> tuple[str, dict[str, str]]:
        self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".modal-content")))
        title = self.driver.find_element(By.ID, "example-modal-sizes-title-lg").text.strip()
        summary: dict[str, str] = {}
        rows = self.driver.find_elements(By.CSS_SELECTOR, ".modal-body table tbody tr")
        for row in rows:
            cells = [td.text.strip() for td in row.find_elements(By.TAG_NAME, "td")]
            if len(cells) >= 2:
                summary[cells[0]] = cells[1]
        return title, summary


class DemoQAWebTablesPage:
    URL = f"{BASE_URL}/webtables"

    def __init__(self, driver: webdriver.Chrome, timeout: int = 20) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self) -> int:
        self.driver.get(self.URL)
        self.wait.until(EC.visibility_of_element_located((By.ID, "addNewRecordButton")))
        self.driver.execute_script(
            """
            document.querySelectorAll('#fixedban, footer, iframe[id^="google_ads"]').forEach(el => el.remove());
            """
        )
        return self.get_row_count()

    def get_row_count(self) -> int:
        return len(self.driver.find_elements(By.CSS_SELECTOR, "table tbody tr"))

    def add_record(
        self,
        first_name: str,
        last_name: str,
        email: str,
        age: str,
        salary: str,
        department: str,
    ) -> None:
        self.wait.until(EC.element_to_be_clickable((By.ID, "addNewRecordButton"))).click()
        self.wait.until(EC.visibility_of_element_located((By.ID, "registration-form-modal")))
        self.driver.find_element(By.ID, "firstName").send_keys(first_name)
        self.driver.find_element(By.ID, "lastName").send_keys(last_name)
        self.driver.find_element(By.ID, "userEmail").send_keys(email)
        self.driver.find_element(By.ID, "age").send_keys(age)
        self.driver.find_element(By.ID, "salary").send_keys(salary)
        self.driver.find_element(By.ID, "department").send_keys(department)
        self.driver.find_element(By.ID, "submit").click()
        self.wait.until(EC.invisibility_of_element_located((By.ID, "registration-form-modal")))

    def search(self, query: str) -> None:
        box = self.wait.until(EC.visibility_of_element_located((By.ID, "searchBox")))
        box.click()
        box.send_keys(Keys.CONTROL + "a")
        box.send_keys(Keys.BACKSPACE)
        if query:
            box.send_keys(query)

    def get_visible_rows_text(self) -> list[str]:
        rows = self.driver.find_elements(By.CSS_SELECTOR, "table tbody tr")
        return [row.text.strip() for row in rows]

    def delete_first_visible_row(self) -> None:
        delete_btn = self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "table tbody tr [title='Delete']"))
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", delete_btn)
        delete_btn.click()
