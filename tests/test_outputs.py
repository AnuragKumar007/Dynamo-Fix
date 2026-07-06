import json
from pathlib import Path

EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_valid_json():
    """The report is valid JSON with the required keys."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "no report.json found"
    with open(report_path) as f:
        data = json.load(f)
    for key in EXPECTED:
        assert key in data, f"missing key: {key}"


def test_total_requests():
    """total_requests matches the log line count."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data["total_requests"] == EXPECTED["total_requests"], "wrong total_requests"


def test_unique_ips():
    """unique_ips matches the distinct IP count."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data["unique_ips"] == EXPECTED["unique_ips"], "wrong unique_ips"


def test_top_path():
    """top_path matches the most frequent path."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data["top_path"] == EXPECTED["top_path"], "wrong top_path"
