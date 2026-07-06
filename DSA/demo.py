# class Student:
#     rollno = 18
    
#     def msg(self):
#         print("Hello, I am a student.")


# obj = Student()
# print(obj.rollno)
# obj.msg()


# class Demo:
#     def __init__(self):
#         print("I am constructor and i love to learn python  ")
        
#     #instance method 
#     def info(self):
#         print("one")
        
# obj = Demo()
# obj.info()


# class Hod:
#     def __init__(self):#constructor
#         self.name = "Kumar" #2byte
        
#     #instance method 
#     def info(self):
#         print("My name is ",self.name)
        
# obj = Hod()#object created
# obj.info()



# class Hod:
#     def __init__(self, name, age, rollno):  # parameterized constructor
#         self.name = name
#         self.age = age
#         self.rollno = rollno

#     def show(self):
#         print('name = ', self.name)
#         print('age = ', self.age)
#         print('rollno = ', self.rollno)


# obj = Hod('Arjun', 45, 101)
# obj.show()



# class New:
#     def __init__(self):
#         self.a=10

# Obj1 = New()
# Obj2 = New()    
# Obj3 = New()
# Obj1.a = 20
# print(Obj1.a)  # Output: 20 
# print(Obj2.a)  # Output: 10
# print(Obj3.a)  # Output: 10

# class New:
#     a = 10  # Class (static) variable
    
#     def __init__(self):
#         self.name = "prashant"  # Instance variable

# # Creating three object instances
# Obj1 = New()
# Obj2 = New()
# Obj3 = New()

# # Modifying the class variable
# New.a = 50

# from abc import ABC, abstractmethod
# class Irctc(ABC):#absract class
#     @abstractmethod
#     def bookTIcket(self):#absract method
#         pass


# class Arithamatic:
#     def add(self, a):
#         print(a)
    
#     def add(self, a, b):
#         print(a + b)
    
#     def add(self, a, b, c):
#         print(a + b + c)
        
# obj = Arithamatic()
# obj.add(10, 20, 30)  # Output: 60
# obj.add(10, 20)      # Output: 30
# obj.add(10)          # Output: 10


# class Arithamatic:
#     def __init__(self):
#         print("There is not argument constructor ")
#     def __init__(self, a):
#         print("There is one argument constructor ",)
#     def __init__(self, a, b):
#         print("There is two argument constructor ",)
        
# obj = Arithamatic()
# obj = Arithamatic(10)



class Base: # parent class
    def __init__(self):
        print("Parent class constructor called")
        self.a = "prashant" # public data member
        self.__c = "Ashish" # private member

# Creating a derived class/ child class
class Derived(Base): # child class
    def __init__(self):
        # Calling constructor of Base class
        Base.__init__(self)
        # print("Calling private member of base class: ")
        # print(self.a)
        # print(self.__c)

# obj1 = Derived()
# print(obj1.a)
# print(obj1.__c)

obj2 = Base()
print(obj2.a) # Accessible
print(obj2.__c) # Not Accessible


