from abc import ABC, abstractmethod
from typing import Any


class BaseAeroplanesAPI(ABC):
    """Абстрактный класс для работы с API самолетов."""

    @abstractmethod
    def get_aeroplanes(self, country: str) -> Any:
        """Получение списка самолетов по стране."""
        pass
