"""Robot Framework Listener (API v3) that builds the Executive Light Colorful Graphical HTML Report.

Usage:
    robot --listener reporting/robot_listener.py --outputdir reports/robot-report tests/robot_tests
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from reporting.report_generator import generate_html_report


def _parse_doc(doc: str) -> dict[str, str]:
    parsed: dict[str, str] = {}
    for line in (doc or "").splitlines():
        line = line.strip()
        if ":" in line:
            key, val = line.split(":", 1)
            parsed[key.strip().lower()] = val.strip()
    return parsed


class robot_listener:
    ROBOT_LISTENER_API_VERSION = 3

    def __init__(self, output_dir: str = "reports/robot-report") -> None:
        self.output_dir = PROJECT_ROOT / output_dir
        self.results: list[dict[str, Any]] = []

    def end_test(self, data: Any, result: Any) -> None:
        meta = _parse_doc(getattr(result, "doc", ""))
        tags = list(getattr(result, "tags", []))

        test_id = meta.get("test_id") or next((t for t in tags if t.upper().startswith("TC-")), result.name)
        site_name = meta.get("site", "Unknown")
        base_url = meta.get("base_url", "")
        url = meta.get("url", base_url)
        category = meta.get("category", "UI FLOW")
        short_name = meta.get("short_name", result.name)
        description = meta.get("checks", result.doc or result.name)
        why_important = meta.get("why", "Validates end-to-end browser UI behavior via Robot Framework.")

        elapsed_ms = 0.0
        if hasattr(result, "elapsed_time") and result.elapsed_time is not None:
            elapsed_ms = round(result.elapsed_time.total_seconds() * 1000.0, 1)
        elif hasattr(result, "elapsedtime"):
            elapsed_ms = float(result.elapsedtime)

        assertions: list[dict[str, Any]] = []
        steps: list[str] = []
        for item in getattr(result, "body", []):
            kw_name = getattr(item, "name", None)
            if not kw_name:
                continue
            kw_status = getattr(item, "status", "PASS")
            args = [str(a) for a in getattr(item, "args", ())]
            label = f"{kw_name} ({', '.join(args[:2])})" if args else kw_name
            steps.append(label)
            assertions.append({"label": label, "passed": kw_status == "PASS"})

        self.results.append(
            {
                "test_id": test_id,
                "name": result.name,
                "short_name": short_name,
                "site_name": site_name,
                "base_url": base_url,
                "url": url,
                "category": category,
                "browser": "Chrome Headless (Robot SeleniumLibrary)",
                "duration_ms": elapsed_ms,
                "description": description,
                "why_important": why_important,
                "assertions": assertions,
                "evidence": {
                    "robot_tags": tags,
                    "executed_keywords": steps,
                    "robot_status": result.status,
                },
                "status": "passed" if result.passed else "failed",
                "error_message": "" if result.passed else str(result.message or "Test failed"),
            }
        )

    def close(self) -> None:
        if not self.results:
            return
        self.output_dir.mkdir(parents=True, exist_ok=True)
        json_path = self.output_dir / "results.json"
        html_path = self.output_dir / "ui_test_report.html"
        json_path.write_text(json.dumps(self.results, indent=2, ensure_ascii=False), encoding="utf-8")
        generate_html_report(
            results=self.results,
            output_path=html_path,
            framework="Robot Framework + SeleniumLibrary (Python)",
            title="UI Automation Graphical Report — Robot Framework",
        )
        print(f"\n[REPORT] Robot Graphical HTML report generated: {html_path}")
