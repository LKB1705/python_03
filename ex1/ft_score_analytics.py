import sys


class ScoresError(Exception):
    def __init__(self, message: str = "No scores provided") -> None:
        super().__init__(message)


def est_nombre(element: str) -> bool:
    chiffres = "0123456789"
    if element == "":
        return False
    for caractere in element:
        if caractere not in chiffres:
            return False
    return True


def filter_scores(scores: list[str]) -> list[str]:
    valides: list[str] = []
    for element in scores:
        if est_nombre(element):
            valides = valides + [element]
    return valides


def handle_scores(argv: list[str], scores: list[str]) -> list[str]:
    if len(argv) == 1:
        raise ScoresError()
    valides = filter_scores(argv[1:])
    if len(valides) == 0:
        raise ScoresError("No valid scores provided")
    scores += valides
    return scores


def display_scores(scores: list[str]) -> None:
    i = 0
    print("Scores processed: [", end="")
    while i < len(scores):
        if i == len(scores) - 1:
            print(f"{scores[i]}", end="")
        else:
            print(f"{scores[i]}, ", end="")
        i += 1
    print("]")


def display_stats(scores: list[str]) -> None:
    if len(scores) == 0:
        return
    valeurs: list[int] = [int(score) for score in scores]
    total = sum(valeurs)
    print("Total players:", len(valeurs))
    print("Total score:", total)
    print("Average score:", total / len(valeurs))
    print("Highest score:", max(valeurs))
    print("Lowest score:", min(valeurs))
    print("Score range:", max(valeurs) - min(valeurs))


if __name__ == "__main__":
    scores: list[str] = []
    print("=== Player Score Analytics ===")
    try:
        handle_scores(sys.argv, scores)
        display_scores(scores)
        display_stats(scores)
    except ScoresError as e:
        print(e)
