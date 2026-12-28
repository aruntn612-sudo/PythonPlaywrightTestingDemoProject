import json
from pathlib import Path


TEST_DATA_FILE = (
    Path(__file__).resolve().parents[2]
    / "Test_Data"
    / "QSB"
    / "TestData.json"
)


def load_test_data() -> dict:
    with TEST_DATA_FILE.open(encoding="utf-8") as test_data_file:
        return json.load(test_data_file)