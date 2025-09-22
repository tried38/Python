try:

    num1 = input("Enter the first number: ")
    num2 = input("Enter the second number: ")
    sum_result = int(num1) + int(num2)

    print("The amount is equal to",sum_result)

except ValueError:
    print("Error: Please try again.")