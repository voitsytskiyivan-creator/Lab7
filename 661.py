def get_ticket_data():
    tickets = {}
    for _ in range(3):
        seat_class = input("Введіть клас місць (A, B або C): ")
        price = float(input(
            "Введіть ціну одного квитка для цього класу: "
        ))
        sold = int(input(
            "Введіть кількість проданих квитків для цього класу: "
        ))
        tickets[seat_class] = (price, sold)
    return tickets
def calculate_income(tickets):
    income = {}
    total_income = 0
    for seat_class, (price, sold) in tickets.items():
        class_income = price * sold
        income[seat_class] = class_income
        total_income += class_income
    return income, total_income
ticket_data = get_ticket_data()
income_data, total = calculate_income(ticket_data)  
print((income_data, total))