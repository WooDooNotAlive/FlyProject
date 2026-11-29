import json
import os
import pytest
from src.aeroplane import Aeroplane
from src.json_saver import JSONSaver


@pytest.fixture
def temp_json_file(tmp_path: os.PathLike) -> str:
    file_path = os.path.join(tmp_path, "aeroplanes.json")
    return file_path


def test_json_saver_crud(temp_json_file: str) -> None:
    saver = JSONSaver(temp_json_file)
    p1 = Aeroplane("AFR101", "France", 220.0, 9500.0)
    p2 = Aeroplane("DLH202", "Germany", 240.0, 10500.0)

    saver.add_aeroplane(p1)
    saver.add_aeroplane(p2)
    # duplicate check
    saver.add_aeroplane(p1)

    with open(temp_json_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert len(data) == 2

    # Filter criteria
    french_planes = saver.get_aeroplanes_by_criteria(country="France")
    assert len(french_planes) == 1
    assert french_planes[0].callsign == "AFR101"

    # Delete
    saver.delete_aeroplane(p1)
    with open(temp_json_file, "r", encoding="utf-8") as f:
        updated_data = json.load(f)
    assert len(updated_data) == 1
    assert updated_data[0]["callsign"] == "DLH202"
