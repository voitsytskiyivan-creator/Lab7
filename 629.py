def sum_of_list(numbers):
    total = 0
    for num in numbers:
        total += num
    return total
user_input = input("Введіть цілі числа через пробіл: ")
numbers = list(map(int, user_input.split()))
result = sum_of_list(numbers)
print("Сума елементів списку:", result)