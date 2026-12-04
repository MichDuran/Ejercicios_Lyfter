
import pytest
from bubble_sort_UT import bubble_sort


def test_bubble_sort_small_list():
    # Arrange
    my_list = [5, 2, 9, 1, 5, 6]
    expected_result = [1, 2, 5, 5, 6, 9]

    # Act
    bubble_sort(my_list)

    # Assert
    assert my_list == expected_result


def test_bubble_sort_large_list():
    # Arrange
    my_list = list(range(150, 0, -1))
    expected_result = list(range(1, 151))

    # Act
    bubble_sort(my_list)

    # Assert
    assert my_list == expected_result


def test_bubble_sort_empty_list():
    # Arrange
    my_list = []
    expected_result = []

    # Act
    bubble_sort(my_list)

    # Assert
    assert my_list == expected_result


def test_bubble_sort_invalid_parameter():
    # Arrange
    invalid_parameter = 123

    # Act & Assert
    with pytest.raises(TypeError):
        bubble_sort(invalid_parameter)
