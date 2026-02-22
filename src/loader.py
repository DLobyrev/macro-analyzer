import csv
from typing import List, Dict


def load_data(file_paths: List[str]) -> List[Dict]:
    """
    Читает данные из всех CSV файлов и возвращает единый список записей.
    """
    all_data = []

    for path in file_paths:
        with open(path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                all_data.append(row)

    return all_data
