from src.rolling import rolling_max


def test_rolling_max_example():
    assert rolling_max([1, 3, 2, 5]) == [1, 3, 3, 5]


def test_rolling_max_empty():
    assert rolling_max([]) == []


def test_rolling_max_decreasing():
    assert rolling_max([5, 4, 3]) == [5, 5, 5]
