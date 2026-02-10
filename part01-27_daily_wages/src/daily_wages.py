money = float(input("Hourly wage: "))
time = int(input("Hours worked: "))
day = input("Day of the week: ")
salary = money * time  #  25,5
if day == "Sunday":
    salary = salary * 2

print(f"Daily wages: {salary} euros")