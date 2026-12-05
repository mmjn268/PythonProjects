def addition(a,b): 
    return a + b 

def subtraction(a,b):
    return a - b 

def multiplication(a,b): 
    return a*b 

def division(a,b): 
    return a/b 

def power_calculation(a,b): 
    return a**b


while True: 
    message = int(input("Please select operation  -\n"
        "1. Addition\n"
        "2. Subtraction\n"
        "3. Multiplication\n"
        "4. Division\n"
        "5. Power Calculation\n"))

    while message not in [1, 2, 3, 4, 5]:
        print("Invalid operation. Please select a number between 1 and 5.")

        message = int(input("Please select operation  -\n"
            "1. Addition\n"
            "2. Subtraction\n"
            "3. Multiplication\n"
            "4. Division\n"
            "5. Power Calculation\n"))

    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))

    if message == 1: 
        print(a, "+", b, "=", addition(a,b))

    elif message == 2: 
        print(a, "-", b, "=", subtraction(a,b))

    elif message == 3: 
        print(a, "*", b, "=", multiplication(a,b))

    elif message == 4:
        if b == 0: 
            print("You can't divide with zero")
        else: 
            print(a, "/", b, "=", division(a,b))

    elif message == 5: 
        print(a, "**", b, "=", power_calculation(a,b))