from typing import List, Dict, Callable


def calculate_average_gdp(data: List[Dict]) -> List[List]:
    """
    Считает среднее ВВП по странам.
    Возвращает список списков для tabulate: [[country, gdp], ...]
    """
    country_gdp = {}
    country_count = {}

    for row in data:
        country = row['country']
        gdp = float(row['gdp'])

        if country not in country_gdp:
            country_gdp[country] = 0
            country_count[country] = 0

        country_gdp[country] += gdp
        country_count[country] += 1

    # Считаем среднее
    result = []
    for country in country_gdp:
        average = country_gdp[country] / country_count[country]
        result.append([country, round(average, 2)])

    # Сортировка по убыванию ВВП
    result.sort(key=lambda x: x[1], reverse=True)

    return result


# Регистр отчётов — для расширяемости
REPORTS: Dict[str, Callable] = {
    'average-gdp': calculate_average_gdp,
}


def get_report(name: str):
    """Возвращает функцию отчёта по названию или None"""
    return REPORTS.get(name)
