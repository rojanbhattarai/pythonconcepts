try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero")

except ValueError:
    print("Error: Please enter valid integers")

finally:
    print("the code is finally done ")   #this works even if you return something in the function but if you dont write finally then the code will not run 



     







     