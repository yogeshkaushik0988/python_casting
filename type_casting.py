# This is a simple program that takes a number input from the user, converts it to an integer, adds 50 to it, and then prints the result.
num=input("Enter your number")
num=int(num)+50
print(num)

# This is another version of the program that takes a number input from the user, converts it to a float, adds 50 to it, and then prints the result.
num1=float(input("Enter your number"))
num1=int(num1)+50
print(num1)


# This is a program that takes two number inputs from the user, converts them to integers, adds them together, and then prints the result along with their types.
a=input("Enter your number")
b=input("Enter your number")
print(type(a))
print(type(b))
c=int(a)+int(b)
print(c)
print(type(c))

#Convert 0 and "" into boolean and compare.
num=0
print(bool(num))
num1=""
print(bool(num1))