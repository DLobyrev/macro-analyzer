import tempfile
import os
from src.loader import load_data


class TestLoadData:

    def test_load_single_file(self):
        """Тест: загрузка одного файла"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write('country,year,gdp\n')
            f.write('USA,2023,100\n')
            f.write('USA,2022,200\n')
            temp_path = f.name

        try:
            data = load_data([temp_path])
            assert len(data) == 2
            assert data[0]['country'] == 'USA'
        finally:
            os.unlink(temp_path)

    def test_load_multiple_files(self):
        """Тест: загрузка нескольких файлов"""
        files = []
        for i in range(2):
            with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
                f.write('country,year,gdp\n')
                f.write(f'Country{i},2023,100\n')
                files.append(f.name)

        try:
            data = load_data(files)
            assert len(data) == 2
        finally:
            for f in files:
                os.unlink(f)

    def test_load_empty_file(self):
        """Тест: загрузка пустого файла (только заголовок)"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write('country,year,gdp\n')
            temp_path = f.name

        try:
            data = load_data([temp_path])
            assert len(data) == 0
        finally:
            os.unlink(temp_path)
