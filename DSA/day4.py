# class Person: 
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
        
#     def introduce(self):
#         print(f"My name is {self.name} and I am {self.age} years old.") 
        
# person1 = Person("Alice", 30)
# person1.introduce()  # Output: My name is Alice and I am 30 years old.  



#static method example
# class MathOperations:
#     @staticmethod
#     def add(a, b):
#         return a + b

#     @staticmethod
#     def subtract(a, b):
#         return a - b

#     @staticmethod
#     def multiply(a, b):
#         return a * b

#     @staticmethod
#     def divide(a, b):
#         if b != 0:
#             return a / b
#         else:
#             raise ValueError("Cannot divide by zero.")




# membership operator example
# name = "Alice"
# if "A" in name: 
#     print("A is present in the name.")
    
# print("A" not in name)  # Output: False, since "A" is present in the name.



# for i in range(1,6,2): #i=0
#     print(i)
    
    
    
# for i in range(5,0,-1): #i=0
#     print(i)
    
    
# #print 2 table
# for i in range(1,11):
#     print(f"{2*i}")


# from distro import like
# from matplotlib import table


# # print table of 1 to 20 
# for i in range(1,21):
#     print(f"Table of {i}:")
#     for j in range(1,11):
#         print(f"{i} x {j} = {i*j}")
#     print()  # Print a blank line after each table
    
    
    
# # print table in the fromate like 1  2 3 4 5 6 7 8 9 10    

#                                 # 11 12 13 14 15 16 17 18 19 20



# for i in range(1,21):
#     print(f"  ")
#     for j in range(1,11):
#         print(f" {i*j}", end="\t")  # Use tab for spacing
#     print()  # Print a blank line after each table   
    
    
    
    
# for i in range(1,11):
#     print(i*2, " ", i*2+1, " ", i*2+2, " ", i*2+3, " ", i*2+4, " ", i*2+5, " ", i*2+6, " ", i*2+7, " ", i*2+8, " ", i*2+9)
# print()  # Print a blank line after each table

# for j in range(1,11):
#     print(j*11, " ", j*12, " ", j*13, " ", j*14, " ", j*15, " ", j*16, " ", j*17, " ", j*18, " ", j*19, " ", j*20)





# list1 = [1, 2, 3, 4, 5]

# for i in list1:
#     print(i)



# list = [1,2,3,4,5,6,7,8,9,10]
# sum = 0
# for x in list:
#     sum += x
# print("The sum is:", sum)


# mycart = [10,20,200,300,400,500,600,700,800,900,1000]
# for i in mycart:
#     if i > 500:
#         print("this is my purches cart item ")
#         continue
#     print(i)


# count = 0
# for i in range(9):
#     if i%2 == 0:
#         print(i)
#     else:
#         print(i)
#         count += 1
# print("count of odd numbers is: ", count)


# day = input("Enter the Day: ")
# if day == "saturday" or day=="SUNDAY" or day=="SATURDAY" or day =="sunday":
#     print("Weekend")
# else:
#     print("Working day")


# # flor divisision operator //
# num = 123 #321
# a = num % 10
# num = num //10
# b = num % 10
# c = num // 10
# rev = a*100 + b*10 + c*1
# print("Reverse = ",rev)

# write same program to reverse number = 1234566
# Reverse a 7-digit number

# num = 1234567

# a = num % 10
# num = num // 10

# b = num % 10
# num = num // 10

# c = num % 10
# num = num // 10

# d = num % 10
# num = num // 10

# e = num % 10
# num = num // 10

# f = num % 10
# num = num // 10

# g = num % 10

# rev = a*1000000 + b*100000 + c*10000 + d*1000 + e*100 + f*10 + g

# print("Reverse =", rev)


    

# amount = int(input("Enter the amount: "))
# print("100 notes: ", amount // 100)
# print("50 notes: ", (amount % 100) // 50)
# print("20 notes: ", (amount % 50) // 20)
# print("10 notes: ", (amount % 20) // 10)
# print("5 notes: ", (amount % 10) // 5)
# print("2 notes: ", (amount % 5) // 2)
# print("1 notes: ", (amount % 2) // 1)


# nested if else 
# write a program to accept three age and check the maximum age and print the maximum age .
# from turtle import write


# age1 = int(input("Enter the first age: "))
# age2 = int(input("Enter the second age: "))
# age3 = int(input("Enter the third age: "))

# if age1 >= age2 and age1 >= age3:
#     print("The maximum age is:", age1)
# elif age2 >= age1 and age2 >= age3:
#     print("The maximum age is:", age2)
# else:
#     print("The maximum age is:", age3)
    
    
#  write a program to accept three age and check the maximum age and print the maximum age using nested if else statement.
# from os import write


# age1 = int(input("Enter the first age: "))
# age2 = int(input("Enter the second age: "))
# age3 = int(input("Enter the third age: "))

# if age1 >= age2:
#     if age1 >= age3:
#         print("The maximum age is:", age1)
#     else:
#         print("The maximum age is:", age3)
# else:
#     if age2 >= age3:
#         print("The maximum age is:", age2)
#     else:
#         print("The maximum age is:", age3)
 
 
#  write a program to accept any one character and check whether it is upper case or lowercase or digit or special character, digit, special sysmbol so print the message "Invalid input" and exit the program.  


# ch = input("Enter any one character: ")

# if len(ch) != 1:
#     print("Invalid input")
#     exit()

# if ch.isupper():
#     print("Uppercase letter")
# elif ch.islower():
#     print("Lowercase letter")
# elif ch.isdigit():
#     print("Digit")
# else:
#     print("Special character")
    
    
# ch = input("Enter any one character: ")

# if len(ch) != 1:
#     print("Invalid input")
#     exit()

# ascii_value = ord(ch)

# if ascii_value >= 65 and ascii_value <= 90:
#     print("Uppercase letter")
# elif ascii_value >= 97 and ascii_value <= 122:
#     print("Lowercase letter")
# elif ascii_value >= 48 and ascii_value <= 57:
#     print("Digit")
# else:
#     print("Special character")



# username = input("Enter your username: ")
# password = input("Enter your password: ")
# while username != "admin" or password != "admin":
#     print("Invalid username or password. Please try again.")
#     username = input("Enter your username: ")
#     password = input("Enter your password: ")
 
 
# while True:
#      username = input("Enter your username: ")
#      password = input("Enter your password: ")
#      if username == "admin" and password == "admin":
#          print("Login successful!")
#          break
#      else:
#          print("Invalid Login")

# s = " help4code is the best platform to learn python programming language"
# print(s.find("python"))  # Output: 49
# print(s.find("platform"))  # Output: 23

# # find() method returns the index of the first occurrence of the specified substring. If the substring is not found, it returns -1.


# s = "Kumar", "Sarthak", "Rohit", "Rahul"    
# m = " | ".join(s)
# print(m)  # Output: Kumar | Sarthak | Rohit | Rahul


# s = "Python is the High level programming language"
# print(s.lower())  # Output: python is the high level programming language
# print(s.upper())  # Output: PYTHON IS THE HIGH LEVEL PROGRAMMING LANGUAGE
# print(s.title())  # Output: Python Is The High Level Programming Language
# print(s.swapcase())  # Output: pYTHON IS THE hIGH LEVEL PROGRAMMING LANGUAGE
# print(s.capitalize())  # Output: Python is the high level programming language

# print("Subjects marks: ")
# phy = 50
# chem = 60
# math = 70
# print("Physics:", phy)
# print("physics ={} chemestry = {} math = {}".format(phy, chem, math))
# print("physics = {0} chemestry = {1} math = {2}".format(phy, chem, math))
# print("physics = {x} chemestry = {y} math = {z}".format(x=phy, y=chem, z=math))
# total = phy + chem + math
# print("Total marks = ", total)
# print("Roll NO=","7".zfill(4))


# name = "Help4code"
# for i in name:
#     print(i)

# name = "Prashant"
# i = 0
# for x in name:
#     if x == "n":
#         print("The character present at index ", i, "is: ", x)
#         break
#     i = i + 1 
    
# a = "shiwaleow"
# for i in a:
#     if i =="w":
#         print(i)


# x = ['a','b','c']
# y = ['A','B','C']
# z = [1,2,3,4]
# print(x==y)
# print(x==z)
# print(x!=y )

# a=50
# b=30
# c=20
# d=10
# print


# Removing spaces from the string:
# 1. rstrip() ==> To remove spaces at right hand side
# 2. lstrip() ==> To remove spaces at left hand side
# 3. strip()  ==> To remove spaces both sides

# city = input("Enter your city Name:")
# scity = city.strip()

# if scity == "Hyderabad":
#     print("Hello Hyderbadi..Adab")
# elif scity == "Chennai":
#     print("Hello Madrasi....Vanakkam")
# elif scity == "Bangalore":
#     print("Hello Kannadiga...Shubhodaya")
# else:
#     print("your entered city is invalid")


# Replacing a string with another string:

# s.replace(oldstring, newstring)
# Inside s, every occurrence of oldstring will be replaced with new string.

# s = ""
# s1 = s.replace("difficult", "easy")
# print(s1)

# # All occurrences will be replaced
# s = "ababababababab"
# s1 = s.replace("a", "b")
# print(s1)


# input = 'gasgg54@#vscsd!s*'
# output = 4 

s = "gasgg54@#vscsd!s*"

count = 0

for ch in s:
    if not ((ord(ch) >= 65 and ord(ch) <= 90) or
            (ord(ch) >= 97 and ord(ch) <= 122) or
            (ord(ch) >= 48 and ord(ch) <= 57)):
        count += 1

print(count)
