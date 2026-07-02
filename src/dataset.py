from src.utils import load_csv

class Dataset:

    def __init__(self, name):
        self.name = name
        self._records = []

    def load(self, records):
        self._records = records

    @property
    def row_count(self):
        return len(self._records)

    @property
    def columns(self):
        if len(self._records) == 0:
            return []

        return list(self._records[0].keys())

    def summary(self):
        return {
            "name": self.name,
            "rows": self.row_count,
            "columns": self.columns
        }

    def __repr__(self):
        return f"Dataset(name='{self.name}', rows={self.row_count})"



class CsvDataset(Dataset):
    def __init__(self, name):
        super().__init__(name)

    def load_from_csv(self, path):
        records = load_csv(path)
        self.load(records)

    def filter_by_column(self, column, min_value):
        result = []
        for record in self._records:
            if record[column] >= min_value:
                result.append(record)
        return result