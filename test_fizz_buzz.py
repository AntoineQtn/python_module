from fizz_buzz import fonction


def test_with_nothing():
    assert fonction([]) == []


def test_with_three():
    assert fonction([3]) == ["Fizz"]


def test_with_one():
    assert fonction([1]) == [1]



def test_three_equal_feeze():
    assert fonction([1, 2, 3, 4,  6, 7]) == [1, 2, "Fizz", 4, "Fizz", 7]

def test_five_equal_buzz():
    assert fonction([1, 2, 4, 5, 7, 8, 10]) == [1, 2, 4, "buzz", 7, 8, "buzz"]

