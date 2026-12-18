from health_check import markdown, profile

ROWS = [
    {"name": "A", "score": "10", "active": "true"},
    {"name": "B", "score": "11", "active": "false"},
    {"name": "C", "score": "12", "active": "true"},
    {"name": "D", "score": "13", "active": ""},
    {"name": "D", "score": "13", "active": ""},
    {"name": "E", "score": "100", "active": "true"},
]

def test_profile():
    report = profile(ROWS, ["name", "score", "active"])
    assert report["rows"] == 6
    assert report["duplicate_rows"] == 1
    assert report["columns"]["score"]["type"] == "number"
    assert report["columns"]["active"]["missing"] == 2
    assert 100.0 in report["columns"]["score"]["outliers"]

def test_markdown():
    text = markdown(profile(ROWS, ["name", "score", "active"]))
    assert "# CSV Health Report" in text
    assert "| score | number |" in text
