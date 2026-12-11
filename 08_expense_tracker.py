# Track expenses and compare them with a budget.

budget = float(input("Budget Ro Vared Konid : "))
expenses = int(input("Tedad Expenses Ro Vared Konid : ")) 
expensesCount = range(1, expenses + 1)

expenses_list = []
for num in expensesCount:
    expenses_cash = float(input(f"Enter Expenses {num} : "))
    expenses_list.append(expenses_cash)

payment_sum = 0
for payment in expenses_list:
    payment_sum += payment

largest_payment = expenses_list[0]
smallest_payment = expenses_list[0]

for bigorsmall in expenses_list:
    if bigorsmall > largest_payment:
        largest_payment = bigorsmall
    elif bigorsmall < smallest_payment:
        smallest_payment = bigorsmall


last_budget = budget - payment_sum
if last_budget >= 0:
    print('Within budget : ', last_budget)
else:
    print('Over budget : ', last_budget)

print(f'Largest Bill is {largest_payment}\nSmallest Bill is {smallest_payment}')
print(f'Average: {payment_sum / len(expenses_list)}')
print(f'Sum : {payment_sum}')