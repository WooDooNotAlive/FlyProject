import pytest
from src.aeroplane import Aeroplane


def test_aeroplane_init_valid() -> None:
    plane = Aeroplane("AFR123", "France", 230.5, 10500.0)
    assert plane.callsign == "AFR123"
    assert plane.origin_country == "France"
    assert plane.velocity == 230.5
    assert plane.altitude == 10500.0


def test_aeroplane_init_invalid() -> None:
    plane = Aeroplane("", "", -50.0, None)
    assert plane.callsign == "UNKNOWN"
    assert plane.origin_country == "UNKNOWN"
    assert plane.velocity == 0.0
    assert plane.altitude == 0.0


def test_aeroplane_comparisons() -> None:
    p1 = Aeroplane("P1", "France", 200.0, 10000.0)
    p2 = Aeroplane("P2", "Germany", 250.0, 10000.0)
    p3 = Aeroplane("P3", "Italy", 200.0, 9000.0)
    p4 = Aeroplane("P4", "France", 200.0, 10000.0)

    assert p1 < p2
    assert p2 > p1
    assert p1 <= p4
    assert p1 >= p4
    assert p1 == p4
    assert p3 < p1
    assert p1 != "not an aeroplane"
    with pytest.raises(TypeError):
        _ = p1 < "str"
    with pytest.raises(TypeError):
        _ = p1 > 100
    with pytest.raises(TypeError):
        _ = p1 <= 100
    with pytest.raises(TypeError):
        _ = p1 >= 100


def test_aeroplane_cast_and_to_dict() -> None:
    data_dict = [
        {
            "callsign": "SWR1",
            "origin_country": "Switzerland",
            "velocity": 210.0,
            "altitude": 8000.0,
        }
    ]
    objs = Aeroplane.cast_to_object_list(data_dict)
    assert len(objs) == 1
    assert objs[0].callsign == "SWR1"

    data_raw = [
        [
            "4b1812",
            "SWR438A",
            "Switzerland",
            0,
            0,
            0.0,
            0.0,
            4267.2,
            False,
            189.7,
        ]
    ]
    raw_objs = Aeroplane.cast_to_object_list(data_raw)
    assert len(raw_objs) == 1
    assert raw_objs[0].callsign == "SWR438A"
    assert raw_objs[0].velocity == 189.7
    assert raw_objs[0].altitude == 4267.2

    d = objs[0].to_dict()
    assert d == {
        "callsign": "SWR1",
        "origin_country": "Switzerland",
        "velocity": 210.0,
        "altitude": 8000.0,
    }
    assert Aeroplane.cast_to_object_list([]) == []
    assert Aeroplane.cast_to_object_list(None) == []


def test_aeroplane_str_repr() -> None:
    p = Aeroplane("DLH456", "Germany", 240.0, 11000.0)
    assert "DLH456" in str(p)
    assert "Aeroplane(" in repr(p)
