
def reverse_string(text):
    if not isinstance(text, str):
        raise TypeError("El parámetro debe ser un string.")

    reversed_text = ""

    for character in text:
        reversed_text = character + reversed_text

    return reversed_text


if __name__ == "__main__":
    my_string = "Hola mundo"
    print(reverse_string(my_string))
