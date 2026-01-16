num = int(input("Enter a number: "))
print(f"Number: {num}")

exp_value = int(input("Enter exponent value of the number: "))
print(f"Exponent value: {exp_value}")

if exp_value % 2 ==0:
    print("It is a positive exponent value\n")
    result = num ** exp_value
    print(f"Power of {num} to the exponent {exp_value} is: {result}")
else:
    print("It is not a positive exponent value\n")