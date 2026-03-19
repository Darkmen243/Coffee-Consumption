import tempfile
from csv_reader import read_csv_files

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