"""Завдання 3. Сортувальник файлів за місяцем останньої зміни."""
import math
import sys
from datetime import datetime
from pathlib import Path

from student import print_header

BASE = Path(__file__).resolve().parent
UNITS = ("B", "KB", "MB", "GB")
USAGE = "usage: python3 task3.py [--dry-run] <dir>"


def fail(message, code=1):
    print(message, file=sys.stderr)
    sys.exit(code)


def parse_args(args):
    dry_run = args[:1] == ["--dry-run"]
    if dry_run:
        args = args[1:]
    if len(args) != 1 or args[0].startswith("--"):
        fail(USAGE, 2)
    return dry_run, Path(args[0])


def human_size(size):
    # логарифм за основою 1024 показує номер одиниці
    power = min(int(math.log(size, 1024)), len(UNITS) - 1) if size > 0 else 0
    return f"{size / 1024 ** power:.1f} {UNITS[power]}"


def build_plan(folder):
    """Список (файл, розмір, дата зміни, призначення) від найстарішого."""
    plan = []
    for path in folder.iterdir():
        if not path.is_file():
            continue
        info = path.stat()
        changed = datetime.fromtimestamp(info.st_mtime)
        target = folder / changed.strftime("%Y-%m") / path.name
        plan.append((path, info.st_size, changed, target))
    return sorted(plan, key=lambda item: (item[2], item[0].name))


def check_targets(plan):
    """Перевіряє всі файли до першого переміщення."""
    for _, _, _, target in plan:
        if target.exists():
            fail(f"error: {target} already exists, nothing was moved")
        if target.parent.exists() and not target.parent.is_dir():
            fail(f"error: {target.parent} is not a directory, nothing was moved")


def format_plan(plan):
    width = max(20, max(len(item[0].name) for item in plan) + 1)
    return [f"{path.name:<{width}}{human_size(size):>8}  "
            f"{changed:%d.%m.%Y %H:%M}  -> {target.parent.name}/"
            for path, size, changed, target in plan]


def save_report(lines):
    report = BASE / "reports" / f"organize_{datetime.now():%Y%m%d_%H%M}.txt"
    report.parent.mkdir(exist_ok=True)
    # режим "a": два запуски за одну хвилину не затруть звіт
    with report.open("a", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")
    return report


def main():
    print_header()
    dry_run, folder = parse_args(sys.argv[1:])
    if not folder.is_dir():
        fail(f"error: {folder} is not a directory")
    try:
        plan = build_plan(folder)
        if not plan:
            print(f"no files in {folder}, nothing to do")
            return
        if not dry_run:
            check_targets(plan)
        lines = format_plan(plan)
        print("\n".join(lines))
        summary = f"{len(plan)} files, {len({item[3].parent for item in plan})} folders"
        if dry_run:
            print(f"{summary} (dry run, nothing moved)")
            return
        for path, _, _, target in plan:
            target.parent.mkdir(exist_ok=True)
            path.rename(target)
        print(summary)
        report = save_report(lines + [summary])
    except OSError as error:
        fail(f"error: {error}")
    print(f"report saved to: {report.relative_to(BASE)}")


if __name__ == "__main__":
    main()
