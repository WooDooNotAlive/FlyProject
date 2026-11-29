from typing import List
from src.aeroplane import Aeroplane


def filter_by_country(
    planes: List[Aeroplane], country: str
) -> List[Aeroplane]:
    """Фильтрует самолеты по стране происхождения."""
    if not country:
        return planes
    target = country.lower().strip()
    return [
        p for p in planes if p.origin_country.lower() == target
    ]


def filter_by_altitude_range(
    planes: List[Aeroplane], alt_range: str
) -> List[Aeroplane]:
    """Фильтрует самолеты по диапазону высот (формат: min - max или min)."""
    if not alt_range or not alt_range.strip():
        return planes

    parts = [p.strip() for p in alt_range.replace("-", " ").split()]
    try:
        if len(parts) == 1:
            min_alt = float(parts[0])
            max_alt = float("inf")
        elif len(parts) >= 2:
            min_alt = float(parts[0])
            max_alt = float(parts[1])
        else:
            return planes
    except ValueError:
        return planes

    return [p for p in planes if min_alt <= p.altitude <= max_alt]


def sort_aeroplanes(planes: List[Aeroplane]) -> List[Aeroplane]:
    """Сортирует самолеты по убыванию высоты и скорости."""
    return sorted(planes, reverse=True)


def get_top_aeroplanes(
    planes: List[Aeroplane], top_n: int
) -> List[Aeroplane]:
    """Возвращает первые N самолетов из списка."""
    if top_n <= 0:
        return []
    return planes[:top_n]


def print_aeroplanes(planes: List[Aeroplane]) -> None:
    """Выводит информацию о самолетах в красивом виде."""
    if not planes:
        print("\nСписок самолетов пуст.")
        return

    print("\n" + "=" * 65)
    print(f"{'НАЙДЕННЫЕ САМОЛЕТЫ':^65}")
    print("=" * 65)
    for index, plane in enumerate(planes, start=1):
        print(f"{index:>2}. {plane}")
    print("=" * 65)
