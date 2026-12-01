"""Module for working with files: list, search and create.

Author: Teodorovych Oskar, group IT-32.
"""

import os


def list_files(directory):
    """Return the list of files in a directory.

    Args:
        directory (str): path to the directory to scan.

    Returns:
        list[str]: sorted names of regular files located directly in
        `directory` (subdirectories are not included).
    """
    # Беремо лише файли, папки пропускаємо
    return sorted(
        name
        for name in os.listdir(directory)
        if os.path.isfile(os.path.join(directory, name))
    )


def find_files(directory, substring):
    """Find files whose name contains a given substring.

    The search is case-insensitive.

    Args:
        directory (str): path to the directory to scan.
        substring (str): text that must be present in the file name.

    Returns:
        list[str]: sorted names of the files that contain `substring`.
        The list is empty if nothing was found.
    """
    needle = substring.lower()
    # Використовуємо list_files, щоб не дублювати код
    return [name for name in list_files(directory) if needle in name.lower()]


def create_file(path, text):
    """Create a new file with the given text.

    If the file already exists, its content is replaced.

    Args:
        path (str): path of the file to create.
        text (str): text to write into the file.

    Returns:
        str: absolute path of the created file.
    """
    with open(path, "w", encoding="utf-8") as file:
        file.write(text)
    return os.path.abspath(path)


if __name__ == "__main__":
    # Самоперевірка модуля: працює лише при прямому запуску файлу
    import tempfile

    with tempfile.TemporaryDirectory() as tmp_dir:
        # Готуємо тестові файли та одну папку
        create_file(os.path.join(tmp_dir, "notes.txt"), "first note")
        create_file(os.path.join(tmp_dir, "report_2026.txt"), "report text")
        create_file(os.path.join(tmp_dir, "image.png"), "fake image")
        os.mkdir(os.path.join(tmp_dir, "sub_folder"))

        files = list_files(tmp_dir)
        print("list_files:", files)
        assert files == ["image.png", "notes.txt", "report_2026.txt"]

        found = find_files(tmp_dir, "REPORT")
        print("find_files('REPORT'):", found)
        assert found == ["report_2026.txt"]

        nothing = find_files(tmp_dir, "missing")
        print("find_files('missing'):", nothing)
        assert nothing == []

        new_path = create_file(os.path.join(tmp_dir, "new.txt"), "hello")
        print("create_file:", os.path.basename(new_path))
        with open(new_path, encoding="utf-8") as check:
            assert check.read() == "hello"

    print("All self-checks passed")
