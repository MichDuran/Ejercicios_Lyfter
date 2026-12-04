
from math import isqrt


def is_prime(number):
    if type(number) is not int:
        raise TypeError("El parámetro debe ser un número entero.")

    if number < 2:
        return False

    for divisor in range(2, isqrt(number) + 1):
        if number % divisor == 0:
            return False

    return True


def get_prime_numbers(numbers_list):
    if not isinstance(numbers_list, list):
        raise TypeError("El parámetro debe ser una lista.")

    prime_numbers = []

    for number in numbers_list:
        if is_prime(number):
            prime_numbers.append(number)

    return prime_numbers


if __name__ == "__main__":
    my_list = [1, 4, 6, 7, 13, 9, 67]

    print("Lista original:", my_list)
    print("Números primos:", get_prime_numbers(my_list))
