from unittest.mock import MagicMock, patch
from src.api import APIAdapter


@patch("src.api.get")
def test_get_aeroplanes_success(mock_get: MagicMock) -> None:
    nominatim_resp = MagicMock()
    nominatim_resp.json.return_value = [
        {"boundingbox": ["41.3", "51.1", "-5.1", "9.5"]}
    ]
    nominatim_resp.raise_for_status.return_value = None

    opensky_resp = MagicMock()
    opensky_resp.json.return_value = {
        "time": 1766142246,
        "states": [
            [
                "4b1812",
                "SWR438A",
                "Switzerland",
                1766166618,
                1766166618,
                -0.0168,
                51.0888,
                4267.2,
                False,
                189.7,
                129.39,
                14.63,
                None,
                4282.44,
            ]
        ],
    }
    opensky_resp.raise_for_status.return_value = None

    mock_get.side_effect = [nominatim_resp, opensky_resp]

    api = APIAdapter()
    planes = api.get_aeroplanes("France")
    assert len(planes) == 1
    assert planes[0].callsign == "SWR438A"
    assert planes[0].origin_country == "Switzerland"
    assert planes[0].altitude == 4267.2
    assert planes[0].velocity == 189.7
    assert api.aeroplanes is not None


@patch("src.api.get")
def test_get_aeroplanes_nominatim_empty(mock_get: MagicMock) -> None:
    nominatim_resp = MagicMock()
    nominatim_resp.json.return_value = []
    nominatim_resp.raise_for_status.return_value = None
    mock_get.return_value = nominatim_resp

    api = APIAdapter()
    planes = api.get_aeroplanes("UnknownCountry")
    assert planes == []


@patch("src.api.get")
def test_get_aeroplanes_network_error(mock_get: MagicMock) -> None:
    mock_get.side_effect = Exception("Connection error")
    api = APIAdapter()
    planes = api.get_aeroplanes("France")
    assert planes == []
