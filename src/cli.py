import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.loader import load_data
from src.reports import get_report, REPORTS
from tabulate import tabulate


def parse_args():
    parser = argparse.ArgumentParser(
        description='Анализ макроэкономических данных'
    )
    parser.add_argument(
        '--files',
        nargs='+',
        required=True,
        help='Пути к CSV файлам с данными'
    )
    parser.add_argument(
        '--report',
        required=True,
        help='Название отчёта (например, average-gdp)'
    )
    return parser.parse_args()


def main():
    args = parse_args()

    # Проверка существования файлов
    for file_path in args.files:
        if not Path(file_path).exists():
            print(f"Ошибка: файл '{file_path}' не найден")
            return 1

    # Загружаем данные
    data = load_data(args.files)

    # Получаем функцию отчёта
    report_func = get_report(args.report)
    if not report_func:
        print(f"Ошибка: отчёт '{args.report}' не найден")
        print(f"Доступные отчёты: {', '.join(REPORTS.keys())}")
        return 1

    # Формируем отчёт
    report_data = report_func(data)

    # Вывод таблицы
    print(tabulate(report_data, headers=['country', 'gdp'], tablefmt='grid'))

    return 0


if __name__ == '__main__':
    exit(main())
