import numpy as np


# Задание 1. Создание векторов и матриц
print("Задание 1. Создание векторов и матриц")

hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)
print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)


# Задание 2. Индексы и срезы в векторе
print("\nЗадание 2. Индексы и срезы в векторе")

print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2–5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("Обратный порядок:", hours[::-1])


# Задание 3. Строки и столбцы таблицы
print("\nЗадание 3. Строки и столбцы таблицы")

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("shape:", temperatures.shape)
print("ndim:", temperatures.ndim)
print("size:", temperatures.size)
print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])
print("Фрагмент 2 × 2:\n", temperatures[0:2, 1:3])


# Задание 4. Прямоугольные срезы
print("\nЗадание 4. Прямоугольные срезы")

matrix = np.arange(1, 26).reshape(5, 5)

first_three_rows = matrix[:3, :]
print("Первые три строки:\n", first_three_rows)
print("shape:", first_three_rows.shape)

last_two_rows = matrix[-2:, :]
print("Последние две строки:\n", last_two_rows)
print("shape:", last_two_rows.shape)

first_two_columns = matrix[:, :2]
print("Первые два столбца:\n", first_two_columns)
print("shape:", first_two_columns.shape)

fragment = matrix[1:4, 2:5]
print("Строки с индексами 1–3, столбцы с индексами 2–4:\n", fragment)
print("shape:", fragment.shape)

corner = matrix[-2:, -2:]
print("Правый нижний блок 2 × 2:\n", corner)
print("shape:", corner.shape)


# Задание 5. Изменение массива с помощью срезов
print("\nЗадание 5. Изменение массива с помощью срезов")

# Примеры из условия.
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0
print("Пример с вектором:", vector)

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9
print("Пример с матрицей:\n", small_matrix)

# .copy() создаёт независимый массив: изменения копии не затронут hours.
# При changed_hours = hours обе переменные ссылались бы на один массив.
changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1
print("Изменённый hours:", changed_hours)
print("Исходный hours:", hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100
# Замены выполняются по порядку. Центральный блок перезаписывает
# три нуля во второй строке, поскольку эти элементы входят в блок 3 × 3.
print("Изменённая матрица:\n", changed_matrix)
print("Исходная матрица:\n", matrix)


# Задание 6. Изменение формы
print("\nЗадание 6. Изменение формы")

numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print("numbers:\n", numbers)
print("shape numbers:", numbers.shape)
print("table:\n", table)
print("shape table:", table.shape)
print("transposed:\n", transposed)
print("shape transposed:", transposed.shape)

# В numbers 12 элементов. reshape(3, 4) работает, потому что 3 * 4 = 12.
# reshape(5, 3) вызвал бы ValueError: для формы (5, 3) нужно 15 элементов.
