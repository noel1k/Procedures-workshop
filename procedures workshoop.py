#write the def
def add_numbers(num1, num2):
    result = num1 + num2
    return result

#ask the user to input two numbers, and set them to the paramaters of the def
num1 = int(input("Please input a number: "))
num2 = int(input("Please input another number: "))

#set total to the call of the def, so that the return of the def replaces the total
total = add_numbers(num1,num2)
print(f"when you add {num1} to {num2} you get {total}")

