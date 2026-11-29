from src.aeroplane import Aeroplane


def filter_aeroplanes(
    aeroplanes: list[Aeroplane], countries: list[str]
) -> list[Aeroplane]:
    """Фильтрация самолетов по странам регистрации."""
    if not countries:
        return aeroplanes
    countries_lower = [c.lower() for c in countries]
    return [
        plane
        for plane in aeroplanes
        if plane.origin_country.lower() in countries_lower
    ]


def get_aeroplanes_by_altitude(
    aeroplanes: list[Aeroplane], altitude_range: str
) -> list[Aeroplane]:
    """Фильтрация самолетов по диапазону высот (например, '5000 - 10000')."""
    if not altitude_range or "-" not in altitude_range:
        return aeroplanes
    try:
        min_alt_str, max_alt_str = altitude_range.split("-")
        min_alt = float(min_alt_str.strip())
        max_alt = float(max_alt_str.strip())
        return [
            plane
            for plane in aeroplanes
            if min_alt <= plane.altitude <= max_alt
        ]
    except ValueError:
        return aeroplanes


def sort_aeroplanes(
    aeroplanes: list[Aeroplane], reverse: bool = True
) -> list[Aeroplane]:
    """Сортировка самолетов по высоте (по умолчанию DESC — по убыванию)."""
    return sorted(aeroplanes, reverse=reverse)


def get_top_aeroplanes(
    aeroplanes: list[Aeroplane], top_n: int
) -> list[Aeroplane]:
    """Получение топ-N самолетов."""
    if top_n <= 0:
        return []
    return aeroplanes[:top_n]


def print_aeroplanes(aeroplanes: list[Aeroplane]) -> None:
    """Человекочитаемый вывод списка самолетов в консоль."""
    if not aeroplanes:
        print("Самолеты не найдены по заданным критериям.")
        return
    print("-" * 75)
    for index, plane in enumerate(aeroplanes, start=1):
        print(f"{index:>3}. {plane}")
    print("-" * 75)