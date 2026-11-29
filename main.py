from src.api import APIAdapter
from src.json_saver import JSONSaver
from src.utils import (
    filter_by_altitude_range,
    filter_by_country,
    get_top_aeroplanes,
    print_aeroplanes,
    sort_aeroplanes,
)


def user_interaction() -> None:
    """Функция для взаимодействия с пользователем через консоль."""
    print("=" * 60)
    print("Добро пожаловать в сервис отслеживания самолетов PlaneTracker!")
    print("=" * 60)

    country_search = input(
        "Введите страну для поиска активных рейсов (например, Canada): "
    ).strip()
    if not country_search:
        print("Страна не указана. Завершение работы.")
        return

    api = APIAdapter()
    print(f"\nЗапрос данных о воздушном пространстве: {country_search}...")
    planes_data = api.get_aeroplanes(country_search)

    if not planes_data:
        print("Не удалось получить данные или нет активных самолетов.")
        return

    saver = JSONSaver()
    for plane in planes_data:
        saver.add_aeroplane(plane)

    print(f"Успешно сохранено самолетов в базу: {len(planes_data)}")

    try:
        top_n = int(
            input("\nСколько топ-самолетов вывести по высоте? ").strip()
        )
    except ValueError:
        top_n = 5

    country_filter = input(
        "Введите страну регистрации для фильтрации (или Enter для всех): "
    ).strip()

    alt_range = input(
        "Введите диапазон высоты в метрах (например, 5000-11000 или Enter): "
    ).strip()

    filtered_planes = planes_data
    if country_filter:
        filtered_planes = filter_by_country(filtered_planes, country_filter)

    if alt_range:
        filtered_planes = filter_by_altitude_range(filtered_planes, alt_range)

    sorted_planes = sort_aeroplanes(filtered_planes)
    top_planes = get_top_aeroplanes(sorted_planes, top_n)

    print_aeroplanes(top_planes)


if __name__ == "__main__":
    user_interaction()
