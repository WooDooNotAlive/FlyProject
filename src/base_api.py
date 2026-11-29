from abc import ABC, abstractmethod
from typing import Any


class BaseAeroplanesAPI(ABC):
    """Абстрактный класс для работы с API самолетов и геоданных."""

    @abstractmethod
    def get_country_coordinates(self, country: str) -> list[float]:
        """Получить координаты boundingbox (юг, север, запад, восток)."""
        pass

    @abstractmethod
    def get_aeroplanes(self, country: str) -> list[dict[str, Any]]:
        """Получить список самолетов в воздушном пространстве страны."""
        pass