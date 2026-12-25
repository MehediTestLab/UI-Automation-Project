"""Playwright Page Object Models for DemoQA (https://demoqa.com)."""

from __future__ import annotations

from playwright.sync_api import Page, expect

BASE_URL = "https://demoqa.com"


class DemoQAPracticeFormPage:
    URL = f"{BASE_URL}/automation-practice-form"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.heading = page.locator("h1")
        self.form = page.locator("form#userForm")
        self.first_name = page.locator("#firstName")
        self.last_name = page.locator("#lastName")
        self.email = page.locator("#userEmail")
        self.mobile = page.locator("#userNumber")
        self.current_address = page.locator("#currentAddress")
        self.submit_button = page.locator("#submit")
        self.modal_content = page.locator(".modal-content")
        self.modal_title = page.locator("#example-modal-sizes-title-lg")
        self.modal_rows = page.locator(".modal-body table tbody tr")
        self.close_modal_button = page.locator("#closeLargeModal")

    def open(self) -> str:
        self.page.goto(self.URL, wait_until="domcontentloaded", timeout=30000)
        expect(self.first_name).to_be_visible(timeout=15000)
        self._dismiss_overlays()
        return self.heading.inner_text().strip()

    def _dismiss_overlays(self) -> None:
        self.page.evaluate(
            """() => {
                document.querySelectorAll('#fixedban, footer, iframe[id^="google_ads"]').forEach(el => el.remove());
            }"""
        )

    def submit(self) -> None:
        self.submit_button.scroll_into_view_if_needed()
        self.submit_button.click()

    def is_form_validated_with_errors(self) -> tuple[bool, bool]:
        form_classes = self.form.get_attribute("class") or ""
        first_name_valid = bool(self.first_name.evaluate("el => el.checkValidity()"))
        return ("was-validated" in form_classes), (not first_name_valid)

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

        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        if email:
            self.email.fill(email)
        self.page.locator(f"label[for='gender-radio-{gender_map[gender]}']").click()
        self.mobile.fill(mobile)
        self.page.locator(f"label[for='hobbies-checkbox-{hobby_map[hobby]}']").click()
        self.current_address.fill(address)

    def read_submission_modal(self) -> tuple[str, dict[str, str]]:
        expect(self.modal_content).to_be_visible(timeout=15000)
        title = self.modal_title.inner_text().strip()
        summary: dict[str, str] = {}
        for row in self.modal_rows.all():
            cells = row.locator("td").all_inner_texts()
            if len(cells) >= 2:
                summary[cells[0].strip()] = cells[1].strip()
        return title, summary


class DemoQAWebTablesPage:
    URL = f"{BASE_URL}/webtables"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.add_button = page.locator("#addNewRecordButton")
        self.search_box = page.locator("#searchBox")
        self.table_rows = page.locator("table tbody tr")
        self.modal_title = page.locator("#registration-form-modal")
        self.first_name = page.locator("#firstName")
        self.last_name = page.locator("#lastName")
        self.email = page.locator("#userEmail")
        self.age = page.locator("#age")
        self.salary = page.locator("#salary")
        self.department = page.locator("#department")
        self.submit_button = page.locator("#submit")

    def open(self) -> int:
        self.page.goto(self.URL, wait_until="domcontentloaded", timeout=30000)
        expect(self.add_button).to_be_visible(timeout=15000)
        self.page.evaluate(
            """() => {
                document.querySelectorAll('#fixedban, footer, iframe[id^="google_ads"]').forEach(el => el.remove());
            }"""
        )
        return self.get_row_count()

    def get_row_count(self) -> int:
        return self.table_rows.count()

    def add_record(
        self,
        first_name: str,
        last_name: str,
        email: str,
        age: str,
        salary: str,
        department: str,
    ) -> None:
        self.add_button.click()
        expect(self.modal_title).to_be_visible(timeout=10000)
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.email.fill(email)
        self.age.fill(age)
        self.salary.fill(salary)
        self.department.fill(department)
        self.submit_button.click()
        expect(self.modal_title).to_be_hidden(timeout=10000)

    def search(self, query: str) -> None:
        self.search_box.fill(query)

    def get_visible_rows_text(self) -> list[str]:
        return [row.inner_text().strip() for row in self.table_rows.all()]

    def delete_first_visible_row(self) -> None:
        delete_btn = self.table_rows.first.locator("[title='Delete']")
        expect(delete_btn).to_be_visible(timeout=10000)
        delete_btn.click()
