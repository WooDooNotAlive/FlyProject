from src.aeroplane import Aeroplane
from src.utils import (
    filter_by_altitude_range,
    filter_by_country,
    get_top_aeroplanes,
    print_aeroplanes,
    sort_aeroplanes,
)


def test_filter_by_country() -> None:
    p1 = Aeroplane("P1", "France", 200.0, 8000.0)
    p2 = Aeroplane("P2", "Germany", 220.0, 9000.0)
    res = filter_by_country([p1, p2], "france")
    assert len(res) == 1
    assert res[0].callsign == "P1"


def test_filter_by_altitude_range() -> None:
    p1 = Aeroplane("P1", "France", 200.0, 5000.0)
    p2 = Aeroplane("P2", "Germany", 220.0, 10000.0)
    res = filter_by_altitude_range([p1, p2], "6000-11000")
    assert len(res) == 1
    assert res[0].callsign == "P2"

    res_single = filter_by_altitude_range([p1, p2], "8000")
    assert len(res_single) == 1
    assert res_single[0].callsign == "P2"


def test_sort_and_top() -> None:
    p1 = Aeroplane("P1", "France", 200.0, 5000.0)
    p2 = Aeroplane("P2", "Germany", 220.0, 10000.0)
    sorted_planes = sort_aeroplanes([p1, p2])
    assert sorted_planes[0].callsign == "P2"

    top = get_top_aeroplanes(sorted_planes, 1)
    assert len(top) == 1
    assert top[0].callsign == "P2"
    assert get_top_aeroplanes(sorted_planes, 0) == []


def test_print_aeroplanes(capsys: object) -> None:
    p = Aeroplane("P1", "France", 200.0, 5000.0)
    print_aeroplanes([p])
    print_aeroplanes([])
