from typing import Any, Dict, List


class Aeroplane:
    """Класс, представляющий самолет с параметрами полета."""

    __slots__ = ("callsign", "origin_country", "velocity", "altitude")

    def __init__(
        self,
        callsign: str,
        origin_country: str,
        velocity: float,
        altitude: float,
    ) -> None:
        self.callsign = callsign.strip() if callsign else "UNKNOWN"
        self.origin_country = origin_country if origin_country else "UNKNOWN"
        self.velocity = self._validate_numeric(velocity)
        self.altitude = self._validate_numeric(altitude)

    @staticmethod
    def _validate_numeric(value: Any) -> float:
        """Валидирует числовые значения скорости и высоты."""
        if value is None:
            return 0.0
        try:
            val = float(value)
            return val if val >= 0 else 0.0
        except (ValueError, TypeError):
            return 0.0

    def __repr__(self) -> str:
        return (
            f"Aeroplane(callsign='{self.callsign}', "
            f"origin_country='{self.origin_country}', "
            f"velocity={self.velocity}, altitude={self.altitude})"
        )

    def __str__(self) -> str:
        return (
            f"Рейс: {self.callsign:<8} | "
            f"Страна: {self.origin_country:<15} | "
            f"Высота: {self.altitude:>8.1f} м | "
            f"Скорость: {self.velocity:>6.1f} м/с"
        )

    def __eq__(self, other: Any) -> bool:
        if not isinstance(other, Aeroplane):
            return False
        return (self.altitude, self.velocity) == (
            other.altitude,
            other.velocity,
        )

    def __lt__(self, other: Any) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return (self.altitude, self.velocity) < (
            other.altitude,
            other.velocity,
        )

    def __le__(self, other: Any) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return (self.altitude, self.velocity) <= (
            other.altitude,
            other.velocity,
        )

    def __gt__(self, other: Any) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return (self.altitude, self.velocity) > (
            other.altitude,
            other.velocity,
        )

    def __ge__(self, other: Any) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return (self.altitude, self.velocity) >= (
            other.altitude,
            other.velocity,
        )

    @classmethod
    def cast_to_object_list(cls, planes_data: Any) -> List["Aeroplane"]:
        """Преобразует список данных API или словарей в список объектов."""
        if not planes_data or not isinstance(planes_data, list):
            return []
        result: List["Aeroplane"] = []
        for item in planes_data:
            if isinstance(item, dict):
                result.append(
                    cls(
                        callsign=item.get("callsign", ""),
                        origin_country=item.get("origin_country", ""),
                        velocity=item.get("velocity", 0.0),
                        altitude=item.get("altitude", 0.0),
                    )
                )
            elif isinstance(item, (list, tuple)) and len(item) >= 10:
                callsign = item[1].strip() if item[1] else "UNKNOWN"
                country = item[2].strip() if item[2] else "UNKNOWN"
                velocity = item[9] if item[9] is not None else 0.0
                altitude = (
                    item[7]
                    if item[7] is not None
                    else (
                        item[13]
                        if len(item) > 13 and item[13] is not None
                        else 0.0
                    )
                )
                result.append(
                    cls(
                        callsign=callsign,
                        origin_country=country,
                        velocity=velocity,
                        altitude=altitude,
                    )
                )
        return result

    def to_dict(self) -> Dict[str, Any]:
        """Возвращает словарь с атрибутами самолета."""
        return {
            "callsign": self.callsign,
            "origin_country": self.origin_country,
            "velocity": self.velocity,
            "altitude": self.altitude,
        }
