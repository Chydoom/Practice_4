import numpy as np


def square_of_array(array):
    return array ** 2


def rows_and_columns_sums(array):
    sums_of_rows = np.sum(array, axis=1)
    sums_of_columns = np.sum(array, axis=0)
    return sums_of_rows, sums_of_columns


def count_negative_under_main_diagonal(array):
    new_array = np.tril(array, -1)
    return (new_array < 0).sum()


def get_column_with_max_sum(array):
    sums_of_columns = np.sum(array, axis=0)
    index_of_max_column = np.argmax(sums_of_columns)
    return index_of_max_column, array[:, index_of_max_column]


def delete_column_with_max_element(array):
    shape_of_array = array.shape
    index_of_max_element = np.argmax(array)
    row, column = np.unravel_index(index_of_max_element, shape_of_array)
    return np.delete(array, column, axis=1)


def input_shape():
    input_parts = input(
        "Введите высоту и ширину массива через запятую: ").strip().split(",")
    if len(input_parts) != 2:
        raise ValueError("Ошибка. Введите два целых числа через запятую")
    rows, columns = map(int, input_parts)
    return rows, columns


def get_array(rows, columns):
    while (way_of_creating := input(
        f"{'-' * 50}\n"
        f"Выберите как создать массив\n"
        f"1. Вручную\n"
        f"2. Автоматически\n"
        f"3. Назад\n"
        f"{'-' * 50}\n"
    )).strip() != "3":

        if way_of_creating == "1":
            array = np.zeros(shape=(rows, columns), dtype=int)
            for row in range(rows):
                for column in range(columns):
                    while True:
                        try:
                            array[row, column] = int(input(
                                f"Введите элемент с индексом "
                                f"({row + 1}, {column + 1}): "))
                            break
                        except ValueError:
                            print("Ошибка: введите целое число.")
            print(f"Создан массив: \n"
                  f"{array}")
            return array

        elif way_of_creating == "2":
            array = np.random.randint(0, 101, size=(rows, columns))
            print(f"Создан массив: \n"
                  f"{array}")
            return array

        else:
            print("Ошибка. Введите целое число от 1 до 3")