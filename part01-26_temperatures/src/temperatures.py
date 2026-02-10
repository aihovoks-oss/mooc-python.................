f_deg = float(input("Please type in a temperature (F): "))
c_deg = (f_deg - 32) * 5 / 9
print(f"{f_deg} degrees Fahrenheit equals {c_deg} degrees Celsius")
if c_deg < 0:
    print(f"Brr! It's cold in here!")
