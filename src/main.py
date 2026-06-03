from api import AeroplanesAPI
from aeroplane import Aeroplane
from file_saver import JSONSaver


def user_interaction():
    api = AeroplanesAPI()
    saver = JSONSaver()

    print("=" * 50)
    print("Добро пожаловать в программу отслеживания самолётов!")
    print("=" * 50)

    country = input("\nВведите название страны: ").strip()
    if not country:
        print("Название страны не может быть пустым")
        return

    bbox = api.get_country_bbox(country)
    if not bbox:
        print(f"Не удалось найти координаты для страны '{country}'")
        return

    print(f"Координаты получены: юг={bbox[0]}, север={bbox[1]}, запад={bbox[2]}, восток={bbox[3]}")

    states = api.get_aeroplanes_in_bbox(bbox)
    if not states:
        print("Нет данных о самолётах в указанной области")
        return

    aeroplanes = [Aeroplane.from_state_vector(state) for state in states if len(state) > 13]
    print(f"\nНайдено самолётов: {len(aeroplanes)}")

    for a in aeroplanes:
        saver.add_aeroplane(a)
    print(f"Данные сохранены в файл {saver.filename}")

    try:
        top_n = int(input("\nВведите количество самолётов для вывода в топ N (по высоте): "))
    except ValueError:
        print("Некорректный ввод. Будет выведено 5 самолётов")
        top_n = 5

    sorted_by_altitude = sorted(aeroplanes, key=lambda x: x.baro_altitude, reverse=True)
    top_aeroplanes = sorted_by_altitude[:top_n]

    print(f"\n🏆 Топ {top_n} самолётов по высоте полёта:")
    for i, a in enumerate(top_aeroplanes, 1):
        print(f"  {i}. {a.callsign} | Страна: {a.origin_country} | Высота: {a.baro_altitude:.0f} м | Скорость: {a.velocity:.1f} м/с")

    filter_country = input("\nВведите страну для фильтрации самолётов (или Enter для пропуска): ").strip()
    if filter_country:
        filtered = [a for a in aeroplanes if filter_country.lower() in a.origin_country.lower()]
        print(f"\n✈️ Самолёты, зарегистрированные в стране '{filter_country}':")
        for a in filtered:
            print(f"  - {a.callsign} | ICAO24: {a.icao24} | Высота: {a.baro_altitude:.0f} м")

        if filtered:
            country_saver = JSONSaver(f"aeroplanes_{filter_country}.json")
            for a in filtered:
                country_saver.add_aeroplane(a)
            print(f"\nДанные сохранены в файл aeroplanes_{filter_country}.json")

    print("\n✅ Работа программы завершена")


if __name__ == "__main__":
    user_interaction()