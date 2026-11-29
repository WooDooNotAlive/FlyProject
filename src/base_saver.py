from abc import ABC, abstractmethod
from typing import Any

from src.aeroplane import Aeroplane


class BaseSaver(ABC):
    """Абстрактный класс для сохранения данных о самолетах."""

    @abstractmethod
    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Добавить самолет в хранилище."""
        pass

    @abstractmethod
    def get_aeroplanes_by_criteria(
        self, criteria: dict[str, Any]
    ) -> list[Aeroplane]:
        """Получить самолеты по критериям."""
        pass

    @abstractmethod
    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Удалить самолет из хранилища."""
        pass