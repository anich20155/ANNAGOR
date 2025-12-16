"""
Конвертер CSV в JSON
Преобразует данные из CSV формата в JSON
"""

import csv
import json


def прочитать_csv(путь_к_файлу, разделитель=','):
    """
    Читает данные из CSV файла

    Args:
        путь_к_файлу (str): Путь к CSV файлу
        разделитель (str): Разделитель полей (',' или ';')

    Returns:
        list: Список словарей с данными
    """
    with open(путь_к_файлу, 'r', encoding='utf-8') as файл:
        читалка = csv.DictReader(файл, delimiter=разделитель)
        return list(читалка)


def сохранить_json(данные, путь_к_файлу, отступ=2):
    """
    Сохраняет данные в JSON файл

    Args:
        данные (list): Данные для сохранения
        путь_к_файлу (str): Путь к JSON файлу
        отступ (int): Отступ для форматирования
    """
    with open(путь_к_файлу, 'w', encoding='utf-8') as файл:
        json.dump(данные, файл, ensure_ascii=False, indent=отступ)


def определить_разделитель(путь_к_файлу):
    """
    Определяет разделитель в CSV файле

    Args:
        путь_к_файлу (str): Путь к CSV файлу

    Returns:
        str: Разделитель (',' или ';')
    """
    with open(путь_к_файлу, 'r', encoding='utf-8') as файл:
        первая_строка = файл.readline()

    return ';' if ';' in первая_строка else ','


def конвертировать_csv_в_json(файл_csv, файл_json=None, разделитель=None):
    """
    Основная функция конвертации

    Args:
        файл_csv (str): Путь к CSV файлу
        файл_json (str): Путь к JSON файлу (опционально)
        разделитель (str): Разделитель CSV (опционально)

    Returns:
        bool: True при успешной конвертации
    """
    try:
        # Определяем выходной файл
        if not файл_json:
            if файл_csv.endswith('.csv'):
                файл_json = файл_csv[:-4] + '.json'
            else:
                файл_json = файл_csv + '.json'

        # Определяем разделитель
        if not разделитель:
            разделитель = определить_разделитель(файл_csv)

        # Читаем CSV
        данные = прочитать_csv(файл_csv, разделитель)

        # Сохраняем JSON
        сохранить_json(данные, файл_json)

        # Выводим результат
        print(f"✓ Конвертация завершена")
        print(f"  CSV: {файл_csv}")
        print(f"  JSON: {файл_json}")
        print(f"  Записей: {len(данные)}")

        return True

    except FileNotFoundError:
        print(f"✗ Ошибка: файл '{файл_csv}' не найден")
        return False
    except Exception as ош:
        print(f"✗ Ошибка: {ош}")
        return False


def главная():
    """
    Точка входа в программу
    """
    print("=== Конвертер CSV в JSON ===")

    # Запрашиваем имя CSV файла
    файл_csv = input("Введите имя CSV файла: ").strip()

    if not файл_csv:
        print("✗ Не указано имя файла")
        return

    # Запускаем конвертацию
    конвертировать_csv_в_json(файл_csv)


# Запуск программы
if __name__ == "__main__":
    главная()