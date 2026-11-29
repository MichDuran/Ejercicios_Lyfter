
def count_cases(text):
    if not isinstance(text, str):
        raise TypeError("El parámetro debe ser un string.")

    upper_cases = 0
    lower_cases = 0

    for character in text:
        if character.isupper():
            upper_cases += 1
        elif character.islower():
            lower_cases += 1

    print(f"There's {upper_cases} upper cases and {lower_cases} lower cases")


if __name__ == "__main__":
    my_string = "I love Nación Sushi"
    count_cases(my_string)
