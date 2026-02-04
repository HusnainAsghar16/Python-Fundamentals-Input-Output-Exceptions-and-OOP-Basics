'''Input means taking some information from the user and output means showing results back to
the user'''

#We use input function in python inside a variable for taking input from user
a = input("Whats your name?")
#print is a bult-in funtion in pythion that displays the output
print("your names is",a)


#input function takes input as a string by default. in order to convert it into integer we use int()
b = int(input("Enter your age: "))
print("Your age is ",b )


n = int(input("Enter the number: "))#using int() to conver into an integer
for i in range(1,11):
    print(f"{n} x {i} = {n*i}")#Using print for the output