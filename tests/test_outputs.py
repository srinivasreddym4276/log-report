import json
from pathlib import Path


REPORT = Path("/app/report.json")


def test_success_criterion_1_report_exists():
    """Success criterion 1: The report is written to /app/report.json."""
    assert REPORT.exists(), "report.json was not created"


def test_success_criterion_2_valid_json():
    """Success criterion 2: The report is valid JSON."""
    with REPORT.open() as f:
        json.load(f)


def test_success_criterion_3_required_fields():
    """Success criterion 3: The report contains the required fields."""
    with REPORT.open() as f:
        report = json.load(f)

    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_success_criterion_4_correct_values():
    """Success criterion 4: The report values match the access log."""
    with REPORT.open() as f:
        report = json.load(f)

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"