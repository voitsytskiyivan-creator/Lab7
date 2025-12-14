def is_perfect_number(n):
    if n <= 0:
        return False
    divisors_sum = 0
    for i in range(1, n):
        if n % i == 0:
            divisors_sum += i
    return divisors_sum == n
number = int(input("Введіть додатне ціле число: "))
if is_perfect_number(number):
    print("Число є ідеальним")
else:
    print("Число не є ідеальним")