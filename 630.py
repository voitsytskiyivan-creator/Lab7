def product_of_list(numbers):
    total = 1
    for num in numbers:
        total *= num
    return total
user_input = input("Введіть цілі числа через пробіл: ")
numbers = list(map(int, user_input.split()))
result = product_of_list(numbers)
print("Добуток елементів списку:", result)