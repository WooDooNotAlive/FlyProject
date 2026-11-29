from src.aeroplane import Aeroplane
from src.api import AeroplanesAPI
from src.json_saver import JSONSaver
from src.utils import (
    filter_aeroplanes,
    get_aeroplanes_by_altitude,
    get_top_aeroplanes,
    print_aeroplanes,
    sort_aeroplanes,
)


def user_interaction() -> None:
    """Консольное взаимодействие с пользователем."""
    print("=" * 75)
    print("✈️  Система отслеживания самолетов (PlaneTracker)")
    print("=" * 75)

    api = AeroplanesAPI()
    json_saver = JSONSaver()

    country = input("Введите название страны (например, Spain): ").strip()
    if not country:
        country = "Spain"
        print("Страна не введена, выбрана по умолчанию: Spain")

    print(f"\n📡 Запрашиваем границы и воздушные суда для: {country}...")
    raw_states = api.get_aeroplanes(country)

    if not raw_states:
        print("❌ Не удалось получить данные (или воздушное пространство пусто).")
        return

    aeroplanes = Aeroplane.cast_to_object_list(raw_states)
    print(f"✅ Найдено самолетов в небе: {len(aeroplanes)}")

    # Сохраняем первые 10 самолетов в JSON
    for plane in aeroplanes[:10]:
        json_saver.add_aeroplane(plane)

    try:
        top_n_str = input(
            "\nВведите количество самолетов для вывода в топ N: "
        ).strip()
        top_n = int(top_n_str) if top_n_str else 5
    except ValueError:
        print("Некорректный ввод числа, будет выведено топ 5.")
        top_n = 5

    countries_filter = input(
        "Введите страны регистрации для фильтрации через пробел (или Enter): "
    ).split()

    alt_range = input(
        "Введите диапазон высот полета (например, 5000 - 12000 или Enter): "
    ).strip()

    filtered = filter_aeroplanes(aeroplanes, countries_filter)
    ranged = get_aeroplanes_by_altitude(filtered, alt_range)
    sorted_planes = sort_aeroplanes(ranged, reverse=True)
    top_planes = get_top_aeroplanes(sorted_planes, top_n)

    print(f"\n🏆 Топ-{len(top_planes)} самолетов по высоте полета:")
    print_aeroplanes(top_planes)


if __name__ == "__main__":
    user_interaction()