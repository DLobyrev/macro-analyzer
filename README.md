# Macro Analyzer

Скрипт для анализа макроэкономических данных из CSV-файлов.

## Установка

```bash
pip install -r requirements.txt
```

## Запуск
```bash
python -m src.cli --files data/economic1.csv data/economic2.csv --report average-gdp
```

## Параметры
| Параметр | Обязательный | Описание |
|----------|--------------|----------|
| `--files` | Да | Пути к CSV файлам (можно несколько) |
| `--report` | Да | Название отчёта (сейчас: `average-gdp`) |

## Как добавить новый отчёт
1. В `src/reports.py` создай функцию расчёта.
2. Зарегистрируй её в словаре `REPORTS`.
3. Запускай скрипт с новым именем отчёта: `--report new-name`.


## Тесты
```bash
python -m pytest tests/ --cov=src --cov-report=term-missing
```
