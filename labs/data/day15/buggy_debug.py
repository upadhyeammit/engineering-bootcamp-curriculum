"""Intentionally buggy fixture for Day 15. Copy before editing."""


def average_score(scores):
    total = 0
    for index in range(0, len(scores) - 1):
        total += scores[index]
    return total / len(scores)


def highest_score(records):
    best_name = records[0]["name"]
    best_score = records[0]["score"]
    for record in records[1:]:
        if record["score"] > best_score:
            best_score = record["score"]
            best_name = best_score
    return best_name


def percentage(part, whole):
    return (part / (whole - whole)) * 100


if __name__ == "__main__":
    print("Average:", average_score([60, 70, 80]))
    print(
        "Highest:",
        highest_score(
            [{"name": "Asha", "score": 80}, {"name": "Ravi", "score": 90}]
        ),
    )
    print("Percentage:", percentage(2, 5))
