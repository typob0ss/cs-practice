import numpy as np


def make_table(rows, columns):
    arr = np.arange(rows * columns)
    matrix = arr.reshape(rows, columns)
    return matrix


# print(make_table(2, 3))


def rectangle(matrix, row_start, row_stop, column_start, column_stop) -> np.ndarray:
    matrix_new = matrix[row_start:row_stop, column_start:column_stop]
    return matrix_new


table = make_table(4, 5)
result = rectangle(table, 1, 3, 2, 4)
# print(result)


def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    matrix3 = matrix.copy()
    matrix3[row_start:row_stop, column_start:column_stop] = value
    return matrix3


table = make_table(4, 5)
result = replace_rectangle(table, 1, 3, 2, 4, 99)
# print(result)


def matrix_vector_product(matrix, vector):
    product = matrix @ vector
    return product


m = make_table(2, 3)
v = np.array([1, 10, 100])
print(matrix_vector_product(m, v))
