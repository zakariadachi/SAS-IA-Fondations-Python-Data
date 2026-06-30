from src.utils import (
    load_csv,
    filter_by_min_score,
    summarize
)


if __name__ == "__main__":

    records = load_csv("data/sample.csv")

    print("Total records:", len(records))

    passed = filter_by_min_score(records,10)

    print("Admis :",len(passed))

    print("Résumé :")

    print(summarize(records))