
import pytest
from sum_numbers_UT import sum_numbers


def test_sum_numbers_positive():
    # Arrange
    my_list = [4, 6, 2, 29]
    expected_result = 41

    # Act
    result = sum_numbers(my_list)

    # Assert
    assert result == expected_result


def test_sum_numbers_negative():
    # Arrange
    my_list = [-4, -6, -2, -29]
    expected_result = -41

    # Act
    result = sum_numbers(my_list)

    # Assert
    assert result == expected_result


def test_sum_numbers_float():
    # Arrange
    my_list = [1.5, 2.3, 3.7]
    expected_result = 7.5

    # Act
    result = sum_numbers(my_list)

    # Assert
    assert result == pytest.approx(expected_result)


def test_sum_numbers_empty_list():
    # Arrange
    my_list = []
    expected_result = 0

    # Act
    result = sum_numbers(my_list)

    # Assert
    assert result == expected_result


def test_sum_numbers_invalid_parameter():
    # Arrange
    invalid_parameter = "Hola mundo"

    # Act & Assert
    with pytest.raises(TypeError):
        sum_numbers(invalid_parameter)
