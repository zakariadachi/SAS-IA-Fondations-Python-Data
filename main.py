# from src.utils import (
#     load_csv,
#     filter_by_min_score,
#     summarize
# )


# if __name__ == "__main__":

#     records = load_csv("data/sample.csv")

#     print("Total records:", len(records))

#     passed = filter_by_min_score(records,10)

#     print("Admis :",len(passed))

#     print("Résumé :")

#     print(summarize(records))


from src.dataset import CsvDataset

from src.dataset import CsvDataset

if __name__ == "__main__":
    ds = CsvDataset("Students")
    ds.load_from_csv("data/sample.csv")
    print(ds)
    print("Total records:", ds.row_count)
    passed = ds.filter_by_column("score", 10)
    print("Admis :", len(passed))
    print("Résumé :")
    print(ds.summary())