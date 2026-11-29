
def sort_words(text):
    if not isinstance(text, str):
        raise TypeError("El parámetro debe ser un string.")

    words_list = text.split("-")

    words_list.sort()

    sorted_text = "-".join(words_list)

    return sorted_text


if __name__ == "__main__":
    my_string = "python-variable-funcion-computadora-monitor"
    print(sort_words(my_string))
