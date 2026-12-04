
def sum_numbers(numbers_list):
    if not isinstance(numbers_list, list):
        raise TypeError("El parámetro debe ser una lista.")

    total = 0

    for number in numbers_list:
        total += number

    return total


if __name__ == "__main__":
    my_list = [4, 6, 2, 29]
    print(sum_numbers(my_list))
