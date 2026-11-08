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