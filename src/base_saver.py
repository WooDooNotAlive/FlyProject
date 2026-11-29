from abc import ABC, abstractmethod
from typing import List
from src.aeroplane import Aeroplane


class BaseSaver(ABC):
    """Абстрактный класс для сохранения данных о самолетах."""

    @abstractmethod
    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Добавить объект самолета в хранилище."""
        pass

    @abstractmethod
    def get_aeroplanes_by_criteria(
        self, country: str = "", min_alt: float = 0.0
    ) -> List[Aeroplane]:
        """Получить список самолетов по критериям."""
        pass

    @abstractmethod
    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Удалить объект самолета из хранилища."""
        pass
