from src.reports import calculate_average_gdp, get_report, REPORTS


class TestCalculateAverageGdp:

    def test_average_gdp_single_country(self):
        """Тест: одна страна, несколько лет"""
        data = [
            {'country': 'USA', 'gdp': '100'},
            {'country': 'USA', 'gdp': '200'},
            {'country': 'USA', 'gdp': '300'},
        ]
        result = calculate_average_gdp(data)
        assert len(result) == 1
        assert result[0][0] == 'USA'
        assert result[0][1] == 200.0

    def test_average_gdp_multiple_countries(self):
        """Тест: несколько стран"""
        data = [
            {'country': 'USA', 'gdp': '100'},
            {'country': 'China', 'gdp': '50'},
        ]
        result = calculate_average_gdp(data)
        assert len(result) == 2
        # Проверка сортировки по убыванию
        assert result[0][0] == 'USA'
        assert result[1][0] == 'China'

    def test_average_gdp_sorting(self):
        """Тест: сортировка по убыванию ВВП"""
        data = [
            {'country': 'A', 'gdp': '100'},
            {'country': 'B', 'gdp': '300'},
            {'country': 'C', 'gdp': '200'},
        ]
        result = calculate_average_gdp(data)
        assert result[0][1] == 300.0
        assert result[1][1] == 200.0
        assert result[2][1] == 100.0


class TestGetReport:

    def test_get_existing_report(self):
        """Тест: получение существующего отчёта"""
        func = get_report('average-gdp')
        assert func is not None
        assert func == calculate_average_gdp

    def test_get_nonexistent_report(self):
        """Тест: получение несуществующего отчёта"""
        func = get_report('unknown-report')
        assert func is None


class TestReportsRegistry:

    def test_average_gdp_in_registry(self):
        """Тест: average-gdp зарегистрирован"""
        assert 'average-gdp' in REPORTS
