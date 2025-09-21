try: 
    a = int(input("Enter the first number: "))

    b = int(input("Enter the second number: "))

    print("What kind of operation do you want to perform." 
    "     \n Press + for addition\n Press - for subtraction\n Press / for division\n Press * for multiplication ")

    O = input("Enter Operation: ")

    match O:
        case "+":
            print(f"The result is: {a + b}")
    
        case "-":
            print(f"The result is: {a - b}")
    
        case "*":
            print(f"The result is: {a * b}")
    
        case "/":
            print(f"The result is: {a / b}")
    
        case default:
            print(f"There was an error")


except Exception as e:
    print("Enter a valid value of a and b")