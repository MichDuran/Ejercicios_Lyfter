
import pytest
from prime_numbers_UT import is_prime, get_prime_numbers


# Unit tests for is_prime()

def test_is_prime_true():
    # Arrange
    number = 7
    expected_result = True

    # Act
    result = is_prime(number)

    # Assert
    assert result == expected_result


def test_is_prime_false():
    # Arrange
    number = 9
    expected_result = False

    # Act
    result = is_prime(number)

    # Assert
    assert result == expected_result


def test_is_prime_two():
    # Arrange
    number = 2
    expected_result = True

    # Act
    result = is_prime(number)

    # Assert
    assert result == expected_result


def test_is_prime_one():
    # Arrange
    number = 1
    expected_result = False

    # Act
    result = is_prime(number)

    # Assert
    assert result == expected_result


def test_is_prime_zero():
    # Arrange
    number = 0
    expected_result = False

    # Act
    result = is_prime(number)

    # Assert
    assert result == expected_result


def test_is_prime_negative():
    # Arrange
    number = -7
    expected_result = False

    # Act
    result = is_prime(number)

    # Assert
    assert result == expected_result


def test_is_prime_perfect_square():
    # Arrange
    number = 49
    expected_result = False

    # Act
    result = is_prime(number)

    # Assert
    assert result == expected_result


def test_is_prime_invalid_parameter():
    # Arrange
    invalid_parameter = "Hola"

    # Act & Assert
    with pytest.raises(TypeError):
        is_prime(invalid_parameter)


# Unit tests for get_prime_numbers()

def test_get_prime_numbers_mixed_list():
    # Arrange
    my_list = [1, 4, 6, 7, 13, 9, 67]
    expected_result = [7, 13, 67]

    # Act
    result = get_prime_numbers(my_list)

    # Assert
    assert result == expected_result


def test_get_prime_numbers_all_primes():
    # Arrange
    my_list = [2, 3, 5, 7, 11, 13]
    expected_result = [2, 3, 5, 7, 11, 13]

    # Act
    result = get_prime_numbers(my_list)

    # Assert
    assert result == expected_result


def test_get_prime_numbers_no_primes():
    # Arrange
    my_list = [1, 4, 6, 8, 9, 10]
    expected_result = []

    # Act
    result = get_prime_numbers(my_list)

    # Assert
    assert result == expected_result


def test_get_prime_numbers_empty_list():
    # Arrange
    my_list = []
    expected_result = []

    # Act
    result = get_prime_numbers(my_list)

    # Assert
    assert result == expected_result


def test_get_prime_numbers_repeated():
    # Arrange
    my_list = [7, 4, 7, 13, 9, 13]
    expected_result = [7, 7, 13, 13]

    # Act
    result = get_prime_numbers(my_list)

    # Assert
    assert result == expected_result
