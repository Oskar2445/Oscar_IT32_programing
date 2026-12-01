"""Demo of the teodorovych_files module on real data."""

import os

from teodorovych_files import create_file, find_files, list_files

# Каталог, з яким працюємо: папка, де лежить цей файл
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def main():
    print("Directory:", BASE_DIR)

    # 1. Список файлів у каталозі
    files = list_files(BASE_DIR)
    print("\nFiles in the directory:")
    for name in files:
        print(" -", name)

    # 2. Пошук файлів за підрядком
    substring = "files"
    found = find_files(BASE_DIR, substring)
    print(f"\nFiles with '{substring}' in the name:")
    for name in found:
        print(" -", name)

    # 3. Створення файлу з іменем, прізвищем і групою
    path = os.path.join(BASE_DIR, "student_info.txt")
    text = "Oskar Teodorovych, group IT-32\n"
    created = create_file(path, text)
    print("\nCreated file:", created)

    # Перевіряємо результат ще раз через модуль
    print("Files after creation:", list_files(BASE_DIR))


if __name__ == "__main__":
    main()
