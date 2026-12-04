
import pytest
from reverse_string_UT import reverse_string


def test_reverse_string_normal():
    # Arrange
    my_string = "Hola mundo"
    expected_result = "odnum aloH"

    # Act
    result = reverse_string(my_string)

    # Assert
    assert result == expected_result


def test_reverse_string_empty():
    # Arrange
    my_string = ""
    expected_result = ""

    # Act
    result = reverse_string(my_string)

    # Assert
    assert result == expected_result


def test_reverse_string_single_character():
    # Arrange
    my_string = "A"
    expected_result = "A"

    # Act
    result = reverse_string(my_string)

    # Assert
    assert result == expected_result


def test_reverse_string_special_characters():
    # Arrange
    my_string = "Hola123!"
    expected_result = "!321aloH"

    # Act
    result = reverse_string(my_string)

    # Assert
    assert result == expected_result


def test_reverse_string_invalid_parameter():
    # Arrange
    invalid_parameter = 123

    # Act & Assert
    with pytest.raises(TypeError):
        reverse_string(invalid_parameter)
