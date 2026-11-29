
import pytest
from sort_words_UT import sort_words


def test_sort_words_normal():
    # Arrange
    my_string = "python-variable-funcion-computadora-monitor"
    expected_result = "computadora-funcion-monitor-python-variable"

    # Act
    result = sort_words(my_string)

    # Assert
    assert result == expected_result


def test_sort_words_already_sorted():
    # Arrange
    my_string = "apple-banana-orange"
    expected_result = "apple-banana-orange"

    # Act
    result = sort_words(my_string)

    # Assert
    assert result == expected_result


def test_sort_words_repeated():
    # Arrange
    my_string = "python-java-python-java"
    expected_result = "java-java-python-python"

    # Act
    result = sort_words(my_string)

    # Assert
    assert result == expected_result


def test_sort_words_empty():
    # Arrange
    my_string = ""
    expected_result = ""

    # Act
    result = sort_words(my_string)

    # Assert
    assert result == expected_result


def test_sort_words_single_word():
    # Arrange
    my_string = "python"
    expected_result = "python"

    # Act
    result = sort_words(my_string)

    # Assert
    assert result == expected_result


def test_sort_words_invalid_parameter():
    # Arrange
    invalid_parameter = 123

    # Act & Assert
    with pytest.raises(TypeError):
        sort_words(invalid_parameter)
