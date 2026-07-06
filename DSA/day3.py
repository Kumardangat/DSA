
# try:
#     a = int(input("Enter value of A: "))
#     b = int(input("Enter value of B: "))        
#     print(a/b)
# except ZeroDivisionError:
#     print("Error: Division by zero is not allowed.")
# except ValueError:
#     print("Error: Invalid input. Please enter numeric values.")#




# try:
#     a = int(input("Enter value of A: "))
#     b = int(input("Enter value of B: "))        
#     print(a/b)
# except ZeroDivisionError as message:
#     print("Error: Division by zero is not allowed.", message)
# except ValueError as message:
#     print("Error: Invalid input. Please enter numeric values.", message)#

# try:
#     a = int(input("Enter value of A: "))
#     b = int(input("Enter value of B: ")) 
#     print(a/b)       
# except(ZeroDivisionError, ValueError) as message:
#     print(message)


#we can also use else block with try except block. The else block will be executed if there is no exception in the try block.

# try:
#     a = int(input("Enter value of A: "))
#     b = int(input("Enter value of B: ")) 
#     print(a/b)       
# except(ZeroDivisionError, ValueError) as message:
#     print(message)
# else:
#     print("No exception occurred.")


# try:
#     a = int(input("Enter value of A: "))
#     b = int(input("Enter value of B: ")) 
#     try:
#         print(a/b)
#     except ZeroDivisionError as message:
#         print(message)
# except ValueError as message:
#     print(message)


#quadratic time
# array = [1, 2, 3, 4, 5]
# for i in array:
#     for j in array:
#         print(i, j)


#expontinal time
# def fibonacci(n):
#     if n <= 1:
#         return n
#     else:
#         return fibonacci(n-1) + fibonacci(n-2)  

# import sys

# def add():
#     a = int(input("Enter value of A: "))
#     b = int(input("Enter value of B: "))
#     print(a+b)
    
# def sub():
#     a = int(input("Enter value of A: "))
#     b = int(input("Enter value of B: "))
#     print(a-b)
    
# def mul():
#     a = int(input("Enter value of A: "))
#     b = int(input("Enter value of B: "))
#     print(a*b)

# def div():
#     a = int(input("Enter value of A: "))
#     b = int(input("Enter value of B: "))
#     print(a/b)

# while True:
#     print("1. Addition ")
#     print("2. Subtration")
#     print("3. Multiplication")
#     print("4. Division")
#     print("5. Exit")
#     choice = int(input("Enter your choice: "))
    
#     if choice == 1:
#         add()
#     elif choice == 2:
#         sub()
#     elif choice == 3:
#         mul()
#     elif choice == 4:
#         div()
#     elif choice == 5:
#         sys.exit()
#     else:
#         print("Invalid choice")

# def mov_zeros(nums):
#     write_index = 0
    
#     for i in range(len(nums)):
#         if nums[i] != 0:
#             nums[write_index], nums[i] = nums[i], nums[write_index]
#             write_index += 1
#     return nums

# sample_input = [1,2,3,4]
# print("Input:", sample_input)
# print("output: ", mov_zeros(sample_input))


#stack implementation with size limit 

import sys

class Stack:
    def __init__(self, stacksize):
        self.stacksize = stacksize #stacks size define
        print("Stack has created")
        
    def push(self,value):
        value = int(input("Enter value to push: "))
        if self.stacksize > 0:
            print("Element pushed to stack")
            self.stacksize -= 1
        else:
            print("Stack is full")

size = int(input("Enter the size of stack: "))
while True:
    obj = Stack(size)
    print("1. Push")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        obj.push(size)



