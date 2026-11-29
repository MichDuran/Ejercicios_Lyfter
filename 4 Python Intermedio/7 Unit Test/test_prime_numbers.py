
import pytest
from prime_numbers_UT import is_prime, get_prime_numbers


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
