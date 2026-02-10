eat_time = int(input("How many times a week do you eat at the student cafeteria? "))  #  4
price = float(input("The price of a typical student lunch?"))     #  2,5
all_money = float(input("How much money do you spend on groceries in a week?")) #  28,5
sum = eat_time * price
sum2 = sum + all_money
week = sum2 / 7

print(f"Average food expenditure: Daily: {week} euros;")
print(f"Weekly: {sum2} euros.")
      