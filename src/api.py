from typing import Any, Dict, List, Optional
from requests import get
from src.aeroplane import Aeroplane
from src.base_api import BaseAeroplanesAPI


class APIAdapter(BaseAeroplanesAPI):
    """Класс для получения данных о самолетах через Nominatim и OpenSky."""

    def __init__(self) -> None:
        self.openstreetmap_url = "https://nominatim.openstreetmap.org/search"
        self.opensky_url = "https://opensky-network.org/api/states/all?"
        self.aeroplanes: Optional[Dict[str, Any]] = None

    def get_aeroplanes(self, country: str) -> List[Aeroplane]:
        """Получает самолеты в воздушном пространстве указанной страны."""
        headers_nominatim = {
            "User-Agent": "test-app/1.0",
        }

        params_nominatim = {
            "country": country,
            "format": "json",
            "limit": 1,
        }

        try:
            response = get(
                url=self.openstreetmap_url,
                params=params_nominatim,
                headers=headers_nominatim,
                timeout=10,
            )
            response.raise_for_status()
            data = response.json()
            if not data or not isinstance(data, list):
                return []

            geo_coordinates = data[0].get("boundingbox")
            if not geo_coordinates or len(geo_coordinates) < 4:
                return []

            params = {
                "lamin": geo_coordinates[0],
                "lamax": geo_coordinates[1],
                "lomin": geo_coordinates[2],
                "lomax": geo_coordinates[3],
            }

            response = get(url=self.opensky_url, params=params, timeout=10)
            response.raise_for_status()
            self.aeroplanes = response.json()
        except Exception:
            return []

        if not self.aeroplanes or not isinstance(self.aeroplanes, dict):
            return []

        raw_states = self.aeroplanes.get("states")
        if not raw_states:
            return []

        return Aeroplane.cast_to_object_list(raw_states)


# Алиас для обратной совместимости
AeroplanesAPI = APIAdapter
