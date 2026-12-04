
import pytest
from count_cases_UT import count_cases


def test_count_cases_mixed(capsys):
    # Arrange
    my_string = "I love Nación Sushi"
    expected_result = "There's 3 upper cases and 13 lower cases\n"

    # Act
    count_cases(my_string)
    captured = capsys.readouterr()

    # Assert
    assert captured.out == expected_result


def test_count_cases_upper(capsys):
    # Arrange
    my_string = "HOLA MUNDO"
    expected_result = "There's 9 upper cases and 0 lower cases\n"

    # Act
    count_cases(my_string)
    captured = capsys.readouterr()

    # Assert
    assert captured.out == expected_result


def test_count_cases_lower(capsys):
    # Arrange
    my_string = "hola mundo"
    expected_result = "There's 0 upper cases and 9 lower cases\n"

    # Act
    count_cases(my_string)
    captured = capsys.readouterr()

    # Assert
    assert captured.out == expected_result


def test_count_cases_empty(capsys):
    # Arrange
    my_string = ""
    expected_result = "There's 0 upper cases and 0 lower cases\n"

    # Act
    count_cases(my_string)
    captured = capsys.readouterr()

    # Assert
    assert captured.out == expected_result


def test_count_cases_special_characters(capsys):
    # Arrange
    my_string = "123!@#$"
    expected_result = "There's 0 upper cases and 0 lower cases\n"

    # Act
    count_cases(my_string)
    captured = capsys.readouterr()

    # Assert
    assert captured.out == expected_result


def test_count_cases_invalid_parameter():
    # Arrange
    invalid_parameter = 123

    # Act & Assert
    with pytest.raises(TypeError):
        count_cases(invalid_parameter)
    