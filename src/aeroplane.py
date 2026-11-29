from typing import Any


class Aeroplane:
    """Класс самолета с валидацией и сравнением по высоте и скорости."""

    callsign: str
    origin_country: str
    velocity: float
    altitude: float

    def __init__(
        self,
        callsign: str,
        origin_country: str,
        velocity: float | None,
        altitude: float | None,
    ) -> None:
        """Инициализация объекта с валидацией атрибутов."""
        self.callsign = callsign.strip() if callsign else "UNKNOWN"
        self.origin_country = origin_country if origin_country else "Unknown"

        if velocity is not None and float(velocity) >= 0:
            self.velocity = float(velocity)
        else:
            self.velocity = 0.0

        if altitude is not None and float(altitude) >= 0:
            self.altitude = float(altitude)
        else:
            self.altitude = 0.0

    def __str__(self) -> str:
        """Строковое отображение самолета для пользователя."""
        return (
            f"Рейс: {self.callsign:<8} | "
            f"Страна: {self.origin_country:<15} | "
            f"Высота: {self.altitude:8.1f} м | "
            f"Скорость: {self.velocity:6.1f} м/с"
        )

    def __repr__(self) -> str:
        """Отладочное отображение объекта."""
        return (
            f"Aeroplane('{self.callsign}', '{self.origin_country}', "
            f"{self.velocity}, {self.altitude})"
        )

    def __eq__(self, other: Any) -> bool:
        """Проверка на равенство по высоте и скорости."""
        if not isinstance(other, Aeroplane):
            return False
        return (
            self.altitude == other.altitude and self.velocity == other.velocity
        )

    def __lt__(self, other: "Aeroplane") -> bool:
        """Сравнение: сначала по высоте, при равенстве — по скорости."""
        if not isinstance(other, Aeroplane):
            raise TypeError("Сравнивать можно только объекты Aeroplane")
        if self.altitude == other.altitude:
            return self.velocity < other.velocity
        return self.altitude < other.altitude

    def __le__(self, other: "Aeroplane") -> bool:
        return self < other or self == other

    def __gt__(self, other: "Aeroplane") -> bool:
        if not isinstance(other, Aeroplane):
            raise TypeError("Сравнивать можно только объекты Aeroplane")
        return not self <= other

    def __ge__(self, other: "Aeroplane") -> bool:
        return self > other or self == other

    @classmethod
    def cast_to_object_list(
        cls, states_data: list[list[Any]]
    ) -> list["Aeroplane"]:
        """Преобразует списки векторов состояния OpenSky в объекты."""
        aeroplanes: list[Aeroplane] = []
        for state in states_data:
            if not state or len(state) < 10:
                continue
            callsign = state[1] if state[1] else "UNKNOWN"
            country = state[2] if state[2] else "Unknown"
            altitude = state[7] if state[7] is not None else state[13]
            velocity = state[9]

            aeroplanes.append(
                cls(
                    callsign=str(callsign),
                    origin_country=str(country),
                    velocity=velocity,
                    altitude=altitude,
                )
            )
        return aeroplanes

    def to_dict(self) -> dict[str, Any]:
        """Преобразование объекта в словарь для сохранения в файл."""
        return {
            "callsign": self.callsign,
            "origin_country": self.origin_country,
            "velocity": self.velocity,
            "altitude": self.altitude,
        }