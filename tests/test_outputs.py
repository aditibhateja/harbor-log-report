import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report_data():
    assert REPORT_PATH.exists(), "no report.json found"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    with open(REPORT_PATH) as f:
        try:
            return json.load(f)
        except json.JSONDecodeError as e:
            assert False, f"report.json is not valid JSON: {e}"


def test_criterion_1_total_requests():
    """Verify success criterion 1: total_requests matches the access log request count (6)."""
    data = load_report_data()
    assert isinstance(data, dict), "report.json must contain a JSON object"
    assert "total_requests" in data, "missing 'total_requests' key in report"
    assert data["total_requests"] == 6, f"expected total_requests=6, got {data['total_requests']}"


def test_criterion_2_unique_ips():
    """Verify success criterion 2: unique_ips matches the unique client IP count (3)."""
    data = load_report_data()
    assert isinstance(data, dict), "report.json must contain a JSON object"
    assert "unique_ips" in data, "missing 'unique_ips' key in report"
    assert data["unique_ips"] == 3, f"expected unique_ips=3, got {data['unique_ips']}"


def test_criterion_3_top_path():
    """Verify success criterion 3: top_path matches the most popular requested path ('/index.html')."""
    data = load_report_data()
    assert isinstance(data, dict), "report.json must contain a JSON object"
    assert "top_path" in data, "missing 'top_path' key in report"
    assert data["top_path"] == "/index.html", f"expected top_path='/index.html', got {data['top_path']}"
