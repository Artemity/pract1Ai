import numpy as np


def analyze_electricity_consumption():
    # 1. Создаем массив с начальными данными (7 комнат, 3 времени суток)
    # Столбцы: утро, день, вечер
    # Строки: разные комнаты (кухня, гостиная, спальня, ванная, кабинет, детская, прихожая)
    consumption_data = np.array([
        [2.5, 1.8, 3.2],  # Кухня
        [1.2, 2.1, 4.5],  # Гостиная
        [0.8, 1.5, 2.8],  # Спальня
        [1.5, 0.9, 2.1],  # Ванная
        [2.1, 3.2, 2.7],  # Кабинет
        [1.8, 2.4, 3.1],  # Детская
        [0.7, 1.1, 1.9]  # Прихожая
    ])

    # Названия комнат
    rooms = ['Кухня', 'Гостиная', 'Спальня', 'Ванная', 'Кабинет', 'Детская', 'Прихожая']
    times = ['Утро', 'День', 'Вечер']

    print("Данные потребления электроэнергии (кВт·ч):")
    print("Комната\t\tУтро\tДень\tВечер")
    print("-" * 40)

    for i, room in enumerate(rooms):
        print(f"{room:<12}\t{consumption_data[i][0]:.1f}\t{consumption_data[i][1]:.1f}\t{consumption_data[i][2]:.1f}")

    print("\n" + "=" * 60)

    # 2. Рассчитываем средние показатели
    # Среднее потребление по времени суток (по столбцам)
    avg_morning = np.mean(consumption_data[:, 0])
    avg_day = np.mean(consumption_data[:, 1])
    avg_evening = np.mean(consumption_data[:, 2])

    # Среднее потребление по комнатам (по строкам)
    avg_by_rooms = np.mean(consumption_data, axis=1)

    # Общее среднее потребление
    total_avg = np.mean(consumption_data)

    print("\nСРЕДНИЕ ПОКАЗАТЕЛИ:")
    print(f"Среднее потребление утром: {avg_morning:.2f} кВт·ч")
    print(f"Среднее потребление днем: {avg_day:.2f} кВт·ч")
    print(f"Среднее потребление вечером: {avg_evening:.2f} кВт·ч")
    print(f"Общее среднее потребление: {total_avg:.2f} кВт·ч")

    print("\nСреднее потребление по комнатам:")
    for i, room in enumerate(rooms):
        print(f"{room}: {avg_by_rooms[i]:.2f} кВт·ч")

    print("\n" + "=" * 60)

    # 3. Находим лучшие показатели (минимальное потребление)

    # Лучшие показатели по столбцам (времени суток)
    min_morning_idx = np.argmin(consumption_data[:, 0])
    min_day_idx = np.argmin(consumption_data[:, 1])
    min_evening_idx = np.argmin(consumption_data[:, 2])

    print("\nЛУЧШИЕ ПОКАЗАТЕЛИ (минимальное потребление):")
    print(f"Лучший показатель утром: {rooms[min_morning_idx]} ({consumption_data[min_morning_idx][0]:.1f} кВт·ч)")
    print(f"Лучший показатель днем: {rooms[min_day_idx]} ({consumption_data[min_day_idx][1]:.1f} кВт·ч)")
    print(f"Лучший показатель вечером: {rooms[min_evening_idx]} ({consumption_data[min_evening_idx][2]:.1f} кВт·ч)")

    # Лучшие показатели по строкам (комнатам)
    min_room_consumption = np.min(consumption_data, axis=1)
    best_times_by_room = []

    for i in range(len(rooms)):
        best_time_idx = np.argmin(consumption_data[i])
        best_times_by_room.append(times[best_time_idx])

    print("\nЛучшее время для каждой комнаты (минимальное потребление):")
    for i, room in enumerate(rooms):
        print(f"{room}: {best_times_by_room[i]} ({min_room_consumption[i]:.1f} кВт·ч)")

    # Комната с наименьшим общим потреблением
    min_total_room_idx = np.argmin(np.sum(consumption_data, axis=1))
    print(f"\nКомната с наименьшим общим потреблением: {rooms[min_total_room_idx]} "
          f"({np.sum(consumption_data[min_total_room_idx]):.1f} кВт·ч)")

    # Время суток с наименьшим общим потреблением
    min_total_time_idx = np.argmin(np.sum(consumption_data, axis=0))
    print(f"Время суток с наименьшим общим потреблением: {times[min_total_time_idx]} "
          f"({np.sum(consumption_data[:, min_total_time_idx]):.1f} кВт·ч)")


# Дополнительная функция для визуализации данных
def show_statistics():
    consumption_data = np.array([
        [2.5, 1.8, 3.2],
        [1.2, 2.1, 4.5],
        [0.8, 1.5, 2.8],
        [1.5, 0.9, 2.1],
        [2.1, 3.2, 2.7],
        [1.8, 2.4, 3.1],
        [0.7, 1.1, 1.9]
    ])

    # Суммарное потребление по времени
    total_by_time = np.sum(consumption_data, axis=0)
    times = ['Утро', 'День', 'Вечер']

    print("\nСУММАРНОЕ ПОТРЕБЛЕНИЕ ПО ВРЕМЕНИ СУТОК:")
    for i, time in enumerate(times):
        print(f"{time}: {total_by_time[i]:.1f} кВт·ч")

    # Максимальное потребление
    max_consumption = np.max(consumption_data)
    max_indices = np.where(consumption_data == max_consumption)
    print(f"\nМаксимальное потребление: {max_consumption:.1f} кВт·ч "
          f"(комната, время)")


# Запуск анализа
if __name__ == "__main__":
    print("АНАЛИЗ ПОТРЕБЛЕНИЯ ЭЛЕКТРИЧЕСТВА В РАЗНЫХ КОМНАТАХ")
    print("=" * 60)

    analyze_electricity_consumption()
    show_statistics()