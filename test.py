def add(a,b):
    return(a+b)
def subtract(a,b):
    return(a-b)
def multiply(a,b):
    return(a*b)
def divide(a,b):
    return(a/b)

try:
    user_input=(input("What operation do you want to do:"))
    try:
        if user_input==("addition"):
            a=int(input("What number would you like:"))
            b=int(input("What number would you like:"))
            x=add(a,b)
            print(x)
        elif user_input==("subtraction"):
            a=int(input("What number would you like:"))
            b=int(input("What number would you like:"))
            x=subtract(a,b)
            print(x)
            
        elif user_input==("multiply"):
            a=int(input("What number would you like:"))
            b=int(input("What number would you like:"))
            x=multiply(a,b)
            print(x)
        elif user_input==("division"):
            try:
                a=int(input("What number would you like:"))
                b=int(input("What number would you like:"))
                x=divide(a,b)
                print(x)
            except ZeroDivisionError:
                print("You cannot divide number by 0")


    except ValueError:
        print("You did not enter a number please try again")
    
except ValueError:
    print("invalid input")
        
