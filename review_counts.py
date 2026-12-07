from collections import Counter


def count_reviews_by_repository(repositories: list[str]) -> dict[str, int]:
    """Count completed reviews for each repository named in the input."""
    return dict(Counter(repositories))
