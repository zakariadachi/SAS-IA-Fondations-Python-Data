# PHP code:
#
# $score = 14;
#
# if ($score >= 10) {
#     echo "Admis";
# } else {
#     echo "Recalé";
# }

# Python code:

def check_score(score: int) -> str:
    if score >= 10:
        return "Admis"
    else:
        return "Recalé"



# T2.2 - Boucle et accumulation


# PHP code:
#
# $total = 0;
# foreach ([12, 45, 8, 23] as $price) {
#     $total += $price;
# }
# echo $total;

# Python code:

def sum_prices(prices: list) -> int:
    total = 0

    for price in prices:
        total += price

    return total



# T2.3 - Tableau associatif


# PHP code:
#
# $user = [
#     'name' => 'Sara',
#     'age' => 22,
#     'city' => 'Casablanca'
# ];
#
# echo $user['name'] . " habite à " . $user['city'];

# Python code:

def describe_user(user: dict) -> str:
    return f"{user['name']} habite à {user['city']}"



# T2.4 - Filtrer une liste


# PHP code:
#
# $numbers = [1, -2, 3, -4, 5];
# $positive = array_filter($numbers, fn($n) => $n > 0);

# Python code (Version 1 : filter)

def filter_positive_filter(numbers: list) -> list:
    return list(filter(lambda n: n > 0, numbers))


# Python code (Version 2 : List Comprehension)

def filter_positive_comprehension(numbers: list) -> list:
    return [n for n in numbers if n > 0]



# T2.5 - Compter les occurrences


# PHP code:
#
# $words = ['chat', 'chien', 'chat', 'oiseau', 'chien', 'chat'];
# $counts = [];
#
# foreach ($words as $word) {
#     $counts[$word] = ($counts[$word] ?? 0) + 1;
# }

# Python code:

def count_words(words: list) -> dict:
    counts = {}

    for word in words:
        counts[word] = counts.get(word, 0) + 1

    return counts



# Tests


assert check_score(14) == "Admis"
assert check_score(5) == "Recalé"

assert sum_prices([12, 45, 8, 23]) == 88
assert sum_prices([]) == 0

assert describe_user({
    "name": "Sara",
    "age": 22,
    "city": "Casablanca"
}) == "Sara habite à Casablanca"

assert filter_positive_filter([1, -2, 3, -4, 5]) == [1, 3, 5]

assert filter_positive_comprehension([1, -2, 3, -4, 5]) == [1, 3, 5]

assert count_words([
    "chat",
    "chien",
    "chat",
    "oiseau",
    "chien",
    "chat"
]) == {
    "chat": 3,
    "chien": 2,
    "oiseau": 1
}

assert count_words([]) == {}

print("Tous les tests sont réussis !")