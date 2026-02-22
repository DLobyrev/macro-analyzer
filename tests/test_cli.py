from unittest.mock import patch
from src.cli import parse_args, main


class TestParseArgs:

    @patch('sys.argv', ['cli.py', '--files', 'data.csv', '--report', 'average-gdp'])
    def test_parse_args_valid(self):
        """Тест: валидные аргументы"""
        args = parse_args()
        assert args.files == ['data.csv']
        assert args.report == 'average-gdp'

    @patch('sys.argv', ['cli.py', '--files', 'data1.csv', 'data2.csv', '--report', 'average-gdp'])
    def test_parse_args_multiple_files(self):
        """Тест: несколько файлов"""
        args = parse_args()
        assert len(args.files) == 2


class TestMain:

    @patch('src.cli.Path')
    def test_main_file_not_found(self, mock_path):
        """Тест: файл не найден"""
        mock_path.return_value.exists.return_value = False

        with patch('sys.argv', ['cli.py', '--files', 'nonexistent.csv', '--report', 'average-gdp']):
            result = main()

        assert result == 1

    @patch('src.cli.Path')
    @patch('src.cli.load_data')
    @patch('src.cli.get_report')
    def test_main_report_not_found(self, mock_get_report, mock_load_data, mock_path):
        """Тест: отчёт не найден"""
        mock_path.return_value.exists.return_value = True
        mock_load_data.return_value = []
        mock_get_report.return_value = None

        with patch('sys.argv', ['cli.py', '--files', 'data.csv', '--report', 'unknown']):
            result = main()

        assert result == 1

    @patch('src.cli.Path')
    @patch('src.cli.load_data')
    @patch('src.cli.get_report')
    @patch('src.cli.tabulate')
    def test_main_success(self, mock_tabulate, mock_get_report, mock_load_data, mock_path):
        """Тест: успешное выполнение"""
        mock_path.return_value.exists.return_value = True
        mock_load_data.return_value = [{'country': 'USA', 'gdp': '100'}]
        mock_get_report.return_value = lambda x: [['USA', 100.0]]
        mock_tabulate.return_value = 'table output'

        with patch('sys.argv', ['cli.py', '--files', 'data.csv', '--report', 'average-gdp']):
            result = main()

        assert result == 0
        mock_tabulate.assert_called_once()
