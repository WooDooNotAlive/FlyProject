import json
import os
from typing import Any, Dict, List
from src.aeroplane import Aeroplane
from src.base_saver import BaseSaver


class JSONSaver(BaseSaver):
    """Класс для сохранения и управления данными о самолетах в JSON-файле."""

    def __init__(self, filename: str = "data/aeroplanes.json") -> None:
        self.__filename = filename
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Создает файл и директорию, если они не существуют."""
        dir_name = os.path.dirname(self.__filename)
        if dir_name:
            os.makedirs(dir_name, exist_ok=True)
        if (
            not os.path.exists(self.__filename)
            or os.stat(self.__filename).st_size == 0
        ):
            with open(self.__filename, "w", encoding="utf-8") as file:
                json.dump([], file)

    def _read_data(self) -> List[Dict[str, Any]]:
        """Вспомогательный метод чтения данных из JSON."""
        try:
            with open(self.__filename, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _write_data(self, data: List[Dict[str, Any]]) -> None:
        """Вспомогательный метод записи данных в JSON."""
        with open(self.__filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Добавляет самолет в файл, избегая дублирования по callsign."""
        data = self._read_data()
        plane_dict = aeroplane.to_dict()
        for item in data:
            if item.get("callsign") == aeroplane.callsign:
                return
        data.append(plane_dict)
        self._write_data(data)

    def get_aeroplanes_by_criteria(
        self, country: str = "", min_alt: float = 0.0
    ) -> List[Aeroplane]:
        """Возвращает список самолетов по фильтрам."""
        data = self._read_data()
        filtered = []
        for item in data:
            match_country = (
                not country
                or item.get("origin_country", "").lower() == country.lower()
            )
            match_alt = item.get("altitude", 0.0) >= min_alt
            if match_country and match_alt:
                filtered.append(item)
        return Aeroplane.cast_to_object_list(filtered)

    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Удаляет самолет из файла по callsign."""
        data = self._read_data()
        updated = [
            item for item in data if item.get("callsign") != aeroplane.callsign
        ]
        self._write_data(updated)
