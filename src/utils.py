from pathlib import Path
import csv


def load_csv(path):
    """Lire un fichier CSV."""

    records = []

    with open(path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["age"] = int(row["age"])
            row["score"] = float(row["score"])
            records.append(row)

    return records


def filter_by_min_score(records, min_score):
    """Filtrer les scores."""

    result = []

    for record in records:
        if record["score"] >= min_score:
            result.append(record)

    return result


def average_score(records):
    """Calculer la moyenne."""

    if len(records) == 0:
        return 0.0

    total = 0

    for record in records:
        total +=record["score"]

    return total / len(records)


def summarize(records):
    """Afficher un résumé."""

    if len(records) == 0:
        return {
            "count": 0,
            "avg_score": 0.0,
            "max_score": 0.0,
            "min_score": 0.0
        }

    max_score = records[0]["score"]
    min_score = records[0]["score"]

    for record in records:
        if record["score"] > max_score:
            max_score = record["score"]

        if record["score"] < min_score:
            min_score = record["score"]

    return {
        "count": len(records),
        "avg_score": average_score(records),
        "max_score": max_score,
        "min_score": min_score
    }