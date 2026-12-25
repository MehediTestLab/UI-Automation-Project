"""Selenium WebDriver (Python + Pytest) UI Tests for DemoQA using Page Object Model (POM)."""

from __future__ import annotations

import time
from typing import Any
from selenium import webdriver

from pages.selenium_pages.demoqa_pages import (
    BASE_URL,
    DemoQAPracticeFormPage,
    DemoQAWebTablesPage,
)


def test_demoqa_practice_form_validation_and_submission(
    driver: webdriver.Chrome, report_entry: dict[str, Any]
) -> None:
    """TC-09: Verify DemoQA Practice Form required validation and submission modal data (POM)."""
    form_page = DemoQAPracticeFormPage(driver)
    report_entry.update(
        {
            "test_id": "TC-09",
            "name": "DemoQA — Practice Form Validation & Submission Modal (POM)",
            "short_name": "DemoQA Practice Form",
            "site_name": "DemoQA",
            "base_url": BASE_URL,
            "url": form_page.URL,
            "category": "FORMS",
            "description": (
                "Submits an empty Practice Form to confirm HTML5/Bootstrap required-field validation, "
                "then populates student details, submits the form, and verifies the confirmation modal table."
            ),
            "why_important": (
                "Validates both negative client-side required-field constraints and accurate end-to-end "
                "form submission rendering across text inputs, radio buttons, checkboxes, and modals."
            ),
        }
    )

    start = time.perf_counter()
    heading = form_page.open()
    assert heading == "Practice Form"

    # Negative check: submit empty form and confirm validation triggers without opening modal
    form_page.submit()
    has_validation_class, first_name_invalid = form_page.is_form_validated_with_errors()
    assert has_validation_class is True
    assert first_name_invalid is True
    assert form_page.is_modal_present() is False

    # Positive check: fill required form fields (no personal name/email) and verify modal
    form_page.fill_registration_form(
        first_name="Test",
        last_name="Student",
        gender="Male",
        mobile="1234567890",
        hobby="Sports",
        address="123 QA Automation Ave",
    )
    form_page.submit()

    modal_title, summary = form_page.read_submission_modal()
    assert modal_title == "Thanks for submitting the form"
    assert summary["Student Name"] == "Test Student"
    assert summary.get("Student Email", "") == ""
    assert summary["Gender"] == "Male"
    assert summary["Mobile"] == "1234567890"
    assert summary["Hobbies"] == "Sports"
    assert summary["Address"] == "123 QA Automation Ave"

    report_entry["duration_ms"] = round((time.perf_counter() - start) * 1000, 1)
    report_entry["assertions"] = [
        {"label": "Empty submit triggers 'was-validated' state and blocks submission modal", "passed": True},
        {"label": "Valid form submission displays 'Thanks for submitting the form' modal", "passed": True},
        {"label": "Modal table accurately reflects submitted fields (Gender, Mobile, Hobbies & Address)", "passed": True},
    ]
    report_entry["evidence"] = {
        "architecture": "Page Object Model (POM)",
        "heading": heading,
        "modal_title": modal_title,
        "validation_triggered": has_validation_class,
        "gender": summary["Gender"],
        "hobbies": summary["Hobbies"],
        "verified_fields_count": 5,
    }


def test_demoqa_webtables_add_search_delete(
    driver: webdriver.Chrome, report_entry: dict[str, Any]
) -> None:
    """TC-10: Verify DemoQA Web Tables add, search filter, and delete workflow (POM)."""
    tables_page = DemoQAWebTablesPage(driver)
    report_entry.update(
        {
            "test_id": "TC-10",
            "name": "DemoQA — Web Tables Add, Search & Delete Record (POM)",
            "short_name": "DemoQA Web Tables CRUD",
            "site_name": "DemoQA",
            "base_url": BASE_URL,
            "url": tables_page.URL,
            "category": "TABLES",
            "description": (
                "Adds a synthetic record via the DemoQA Web Tables modal, filters the table by "
                "department to verify the created row, deletes the record, and confirms table count restoration."
            ),
            "why_important": (
                "Verifies dynamic CRUD table operations, modal form persistence, real-time search "
                "filtering, and row deletion state consistency."
            ),
        }
    )

    search_department = "QA Engineering"
    start = time.perf_counter()
    initial_count = tables_page.open()
    assert initial_count >= 1

    tables_page.add_record(
        first_name="Sample",
        last_name="Record",
        email="row01@qa.test",
        age="29",
        salary="95000",
        department=search_department,
    )
    after_add_count = tables_page.get_row_count()
    assert after_add_count == initial_count + 1

    tables_page.search(search_department)
    matched_rows = tables_page.get_visible_rows_text()
    assert len(matched_rows) == 1
    assert "Sample" in matched_rows[0]
    assert search_department in matched_rows[0]

    tables_page.delete_first_visible_row()
    assert tables_page.get_row_count() == 0

    tables_page.search("")
    final_count = tables_page.get_row_count()
    assert final_count == initial_count

    report_entry["duration_ms"] = round((time.perf_counter() - start) * 1000, 1)
    report_entry["assertions"] = [
        {"label": f"Adding new record increments table rows from {initial_count} to {after_add_count}", "passed": True},
        {"label": "Searching by department filters down to the single newly added row", "passed": True},
        {"label": "Deleting the filtered record removes it from search results (0 rows)", "passed": True},
        {"label": f"Clearing search restores original table row count ({final_count})", "passed": True},
    ]
    report_entry["evidence"] = {
        "architecture": "Page Object Model (POM)",
        "initial_row_count": initial_count,
        "after_add_row_count": after_add_count,
        "search_department": search_department,
        "filtered_row_count": len(matched_rows),
        "final_row_count": final_count,
    }
