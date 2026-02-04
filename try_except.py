'''In python try except statments are used to avoid the program from CRASHING. in try block we
write the code that might cause an error and in except we raise exception for that. Try statement must
 have at least one except or finally clause '''

try:
    a = int(input("Enter your number:"))
    b = int(input("Enter your number:"))
    print(a/b)

except ZeroDivisionError:#ZeroDivisionError is a keyword designed specially for divison with 0 exception.
    print("you cannot divide a number by zero")
    
finally:#This is the code that will always execute00
    print("This will always print")


'''some commmon exceptions'''
'''1.ValueError''' # it occurs when a fuction recieves an argument of right type but inappropiate value 
'''2.TypeError''' #it occurs when an operation is applied to an object of incorrect type
'''3.FileNotFoundError''' #it occurs when a file or directori is requested but does not exist 