from analyzer_day29 import parse_line, count_statuses, write_report

def test_parse_line():
    assert parse_line("job1 ok") == ("job1", "ok")
    assert parse_line("job2 failed") == ("job2", "failed")
    assert parse_line("job3") == ("job3", "na")
    assert parse_line("") is None

def test_count_statuses():
    lines = ["job1 ok", "job2 failed", "job1 failed", "job3"]
    summary = count_statuses(lines)
    assert summary == {
        "job1": {"ok": 1, "failed": 1, "na": 0},
        "job2": {"ok": 0, "failed": 1, "na": 0},
        "job3": {"ok": 0, "failed": 0, "na": 1},
    }

def test_write_report(tmp_path):
    summary = {
        "job1": {"ok": 1, "failed": 1, "na": 0},
        "job2": {"ok": 0, "failed": 1, "na": 0},
        "job3": {"ok": 0, "failed": 0, "na": 1},
    }
    report_file = tmp_path / "report.json"
    write_report(summary, report_file)
    with open(report_file) as f:
        import json
        data = json.load(f)
    assert data == summary
