from average import average


def test_average():
    assert average([2, 4]) == 3


def test_average_of_nothing():
    assert average([]) == 0
