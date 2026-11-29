
def bubble_sort(list_to_sort):
    if not isinstance(list_to_sort, list):
        raise TypeError("El parámetro debe ser una lista.")

    n = len(list_to_sort)
    for outer_index in range(0, n - 1):
        has_made_changes = False

        for inner_index in range(0, n - 1 - outer_index):
            current_value = list_to_sort[inner_index]
            next_value = list_to_sort[inner_index + 1]

            print(f"Iteración {outer_index}, {inner_index}. Valor actual: {current_value}, siguiente valor: {next_value}")

            if current_value > next_value:
                print(f"Intercambiando {current_value} y {next_value}")
                list_to_sort[inner_index] = next_value
                list_to_sort[inner_index + 1] = current_value
                has_made_changes = True

        if not has_made_changes:
            print("No se hicieron cambios en esta iteración, la lista ya está ordenada.")
            break


if __name__ == "__main__":
    my_list = [5, 2, 9, 1, 5, 6]
    print("Lista original:", my_list)

    bubble_sort(my_list)
    print("Lista ordenada:", my_list)
