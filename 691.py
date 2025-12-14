def is_magic_square(square):
    n = len(square)
    s = sum(square[0])
    for row in square:
        if sum(row) != s:
            return False
    for j in range(n):
        col_sum = 0
        for i in range(n):
            col_sum += square[i][j]
        if col_sum != s:
            return False
    d1 = 0
    for i in range(n):
        d1 += square[i][i]
    d2 = 0
    for i in range(n):
        d2 += square[i][n - 1 - i]
    return d1 == s and d2 == s
user_input = input("Введіть квадрат, де рядки розділені комами: ")
rows = user_input.split(",")
square = []
for row in rows:
    square.append(list(map(int, row.split())))
print(is_magic_square(square))