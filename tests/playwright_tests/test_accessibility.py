"""Playwright (Python) + axe-core Section 508 / WCAG 2.1 AA Accessibility Audit Tests."""

from __future__ import annotations

import time
from typing import Any
from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import Page

from pages.playwright_pages.saucedemo_pages import SauceDemoLoginPage
from pages.playwright_pages.the_internet_pages import FormAuthPage

WCAG_OPTIONS = {
    "runOnly": {
        "type": "tag",
        "values": ["wcag2a", "wcag2aa", "wcag21aa"],
    }
}


def test_wcag_section508_accessibility_audit(page: Page, report_entry: dict[str, Any]) -> None:
    """TC-08: Automated Section 508 / WCAG 2.1 A & AA accessibility audit via axe-core."""
    report_entry.update(
        {
            "test_id": "TC-08",
            "name": "The Internet & SauceDemo — Section 508 / WCAG 2.1 AA Accessibility Audit (axe-core)",
            "short_name": "WCAG 2.1 / 508 Audit",
            "site_name": "The Internet",
            "base_url": "https://the-internet.herokuapp.com",
            "url": f"{FormAuthPage.URL} & {SauceDemoLoginPage.BASE_URL}",
            "category": "ACCESSIBILITY",
            "description": (
                "Injects Deque's open-source axe-core engine via Playwright to audit both The Internet (/login) "
                "and SauceDemo (/) against WCAG 2.0/2.1 Level A & AA criteria aligned with U.S. Federal Section 508."
            ),
            "why_important": (
                "Verifies federal Section 508 & WCAG 2.1 AA compliance (color contrast, ARIA roles, semantic labels, "
                "landmarks). Note: Automated scanning covers ~30-50% of technical rules and complements manual screen-reader QA."
            ),
        }
    )

    axe = Axe()
    start = time.perf_counter()

    # 1. Audit The Internet Login Page
    auth_page = FormAuthPage(page)
    auth_page.open()
    ti_res = axe.run(page, options=WCAG_OPTIONS)
    ti_passes = ti_res.response.get("passes", [])
    ti_violations = ti_res.response.get("violations", [])

    # 2. Audit SauceDemo Login Page
    sd_page = SauceDemoLoginPage(page)
    sd_page.open()
    sd_res = axe.run(page, options=WCAG_OPTIONS)
    sd_passes = sd_res.response.get("passes", [])
    sd_violations = sd_res.response.get("violations", [])

    report_entry["duration_ms"] = round((time.perf_counter() - start) * 1000, 1)

    assert len(ti_violations) == 0, f"The Internet WCAG violations: {[v['id'] for v in ti_violations]}"
    assert len(sd_violations) == 0, f"SauceDemo WCAG violations: {[v['id'] for v in sd_violations]}"
    assert len(ti_passes) > 0 and len(sd_passes) > 0

    report_entry["assertions"] = [
        {"label": f"The Internet /login passed {len(ti_passes)} WCAG 2.1 A/AA rules with 0 violations", "passed": True},
        {"label": f"SauceDemo / passed {len(sd_passes)} WCAG 2.1 A/AA rules with 0 violations", "passed": True},
        {"label": "Zero critical or serious Section 508 / WCAG 2.1 AA defects detected", "passed": True},
    ]
    report_entry["evidence"] = {
        "engine": "Deque axe-core (via axe-playwright-python)",
        "standards_tested": ["wcag2a", "wcag2aa", "wcag21aa", "Section 508 aligned"],
        "the_internet_login": {
            "passed_rules_count": len(ti_passes),
            "violations_count": len(ti_violations),
            "sample_passed_rules": [r["id"] for r in ti_passes[:8]],
        },
        "saucedemo_login": {
            "passed_rules_count": len(sd_passes),
            "violations_count": len(sd_violations),
            "sample_passed_rules": [r["id"] for r in sd_passes[:8]],
        },
        "coverage_note": "Automated axe-core checks cover ~30-50% of WCAG/Section 508 criteria and complement manual assistive-tech testing.",
    }
