from typing import Any

import requests

from src.base_api import BaseAeroplanesAPI


class AeroplanesAPI(BaseAeroplanesAPI):
    """Класс для работы с Nominatim и OpenSky Network API."""

    NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"
    OPENSKY_URL = "https://opensky-network.org/api/states/all"

    def get_country_coordinates(self, country: str) -> list[float]:
        """Получает границы boundingbox: [юг, север, запад, восток]."""
        params = {
            "q": country,
            "format": "json",
            "polygon_geojson": 0,
        }
        headers = {
            "User-Agent": "AirplaneTrackerCourseworkApp/1.0"
        }
        try:
            response = requests.get(
                self.NOMINATIM_URL,
                params=params,
                headers=headers,
                timeout=10,
            )
            response.raise_for_status()
            data = response.json()
            if not data:
                return []
            bbox = data[0].get("boundingbox", [])
            return [float(coord) for coord in bbox]
        except (requests.RequestException, IndexError, KeyError, ValueError):
            return []

    def get_aeroplanes(self, country: str) -> list[dict[str, Any]]:
        """Получает информацию о самолетах в границах заданной страны."""
        bbox = self.get_country_coordinates(country)
        if not bbox or len(bbox) < 4:
            return []

        lamin, lamax, lomin, lomax = bbox[0], bbox[1], bbox[2], bbox[3]
        params = {
            "lamin": lamin,
            "lamax": lamax,
            "lomin": lomin,
            "lomax": lomax,
        }

        try:
            response = requests.get(
                self.OPENSKY_URL,
                params=params,
                timeout=15,
            )
            response.raise_for_status()
            data = response.json()
            states = data.get("states", [])
            return states if states is not None else []
        except requests.RequestException:
            return []