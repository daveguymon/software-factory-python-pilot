from slug import slug


def test_normalizes_whitespace_and_case() -> None:
    assert slug("  Software   Factory ") == "software-factory"


def test_adjacent_separators() -> None:
    assert slug("Two__ words") == "two-words"
