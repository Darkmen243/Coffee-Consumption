import tempfile
from csv_reader import read_csv_files
from reports.median_coffee import MedianCoffeeReport
import sys
from main import main

def test_read_csv_files():
    content = """student,coffee_spent
A,100
B,200
"""

    with tempfile.NamedTemporaryFile(mode="w+", delete=False) as f:
        f.write(content)
        f.flush()

        data = read_csv_files([f.name])

    assert len(data) == 2
    assert data[0]["student"] == "A"

def test_empty_data():
    report = MedianCoffeeReport([])
    assert report.build() == []

def test_multiple_files(tmp_path):
    file1 = tmp_path / "file1.csv"
    file2 = tmp_path / "file2.csv"

    file1.write_text("student,coffee_spent\nA,100\n")
    file2.write_text("student,coffee_spent\nA,300\n")

    data = read_csv_files([str(file1), str(file2)])

    report = MedianCoffeeReport(data)
    result = report.build()

    assert result[0]["median_coffee"] == 200

def test_median_coffee():
    data = [
        {"student": "A", "coffee_spent": "100"},
        {"student": "A", "coffee_spent": "200"},
        {"student": "A", "coffee_spent": "300"},
        {"student": "B", "coffee_spent": "50"},
        {"student": "B", "coffee_spent": "150"},
    ]

    report = MedianCoffeeReport(data)
    result = report.build()

    assert result == [
        {"student": "A", "median_coffee": 200},
        {"student": "B", "median_coffee": 100},
    ]

def test_full_flow(tmp_path, monkeypatch, capsys):
    file = tmp_path / "data.csv"
    file.write_text("student,coffee_spent\nA,100\nA,200\n")

    monkeypatch.setattr(
        sys,
        "argv",
        ["main.py", "--files", str(file), "--report", "median-coffee"],
    )

    main()

    output = capsys.readouterr().out
    assert "150" in output