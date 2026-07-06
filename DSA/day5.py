# mydict = {
#     101: 'John',
#     102: 'Alice',
#     103: 'Bob',
#     101: 'Charlie',
#     "101": 'Alice'
    
# }
# print(mydict)
# print(type(mydict))


# a = mydict[102]
# print(a)


# mydict[102]="Sarthak"
# print(mydict)


# by default loping statement access the key of the dictionary
# for i in mydict:
#     print(i)
    
    
#  to print the values of the dictionary we can use the values() method   
# for x in mydict.values():
#     print(x)


# items() method returns a view object that displays a list of a dictionary's key-value tuple pairs.
# for x, y in mydict.items():
#     print(x, y)

# mydict["mobile_no"] = 1234567890
# print(mydict)

# mydict = {
#     101: 'John',
#     "profession": 'Engineer',
#     "empid": 12345,}
# print(mydict)
# mydict.pop("profession")
# print(mydict)


# mydict = {
#     101: 'John',
#     "profession": 'Engineer',
#     "empid": 12345,}
# newdict = mydict.copy()
# print(newdict)

#to check dictionary empty or not.
# def check_empty(d):
#     if not d:
#         print("Empty")
#     else:
#         print("Not Empty")

# # Example
# d = {}
# check_empty(d)



#max value in dictionary.

# def max_key(d):
#     key = max(d, key=d.get)
#     print(key)


# # Example
# d = {"A": 50, "B": 30, "C": 70}
# max_key(d)




# def reverse_dictionary(d):
#     reversed_dict = {}

#     for key, value in d.items():
#         reversed_dict[value] = key

#     return reversed_dict


# # Sample Input
# d = {"A": 50, "B": 30, "C": 70}

# # Function Call
# result = reverse_dictionary(d)

# # Output
# print("Original Dictionary:", d)
# print("Reversed Dictionary:", result)




# from re import search


# def linearsearch(array, target_value):
#     for i in range(len(array)):
#         if array[i] == target_value:
#             print("Element found at index:", i)
#             return
#     print("Element not found in the array.")

# array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# target_value = 11                                                                                     


# linearsearch(array, target_value)#calling function 


# find min and max in the array using linear search

# def find_min_max(arr):
#     minimum = arr[0]
#     maximum = arr[0]

#     for i in range(1, len(arr)):
#         if arr[i] < minimum:
#             minimum = arr[i]

#         if arr[i] > maximum:
#             maximum = arr[i]

#     print("Minimum Element =", minimum)
#     print("Maximum Element =", maximum)



# arr = [25, 10, 45, 5, 30, 60, 15]
# find_min_max(arr)



# def majority_element(arr):
#     n = len(arr)

#     for i in range(n):
#         count = 0

#         for j in range(n):
#             if arr[i] == arr[j]:
#                 count += 1

#         if count > n // 2:
#             print("Majority Element =", arr[i])
#             return

#     print("No Majority Element")


# # Driver Code
# arr = [2, 2, 1, 2, 3, 2, 2]
# majority_element(arr)



# whewerver we have to store  data for future purpose we have use file handling concept

# f = open("myfile.txt", "w")  # Open a file in write mode
# print("Name of the file:", f.name)
# print("File mode:", f.mode)
# print("Readable:", f.readable())
# print("Writable:", f.writable())
# print("Closed:", f.closed)
# f.close()
# print("Closed after closing:", f.closed)



# f = open("myfile.txt", "a")  # Open a file in write mode
# f.write("Hello, this is a sample text.\n")
# f.write("This is the second line.\n")
# f.write("This is the third line.\n")

# f.close()
# print("Data written to the file successfully.")

# f = open("newfile.txt", "w")  
# mylist = ['Kumar\n', 'Sarthak\n', 'Arjun\n', 'Ravi\n']
# f.writelines(mylist)  # Write the list of strings to the file
# f.close()
# print("List of strings written to the file successfully.")

# f = open("newfile.txt", "r")  # Open the file in read mode
# content = f.read()  # Read the entire content of the file
# print("Content of the file:")
# print(content)  # Print the content of the file
# f.close()  # Close the file


# with open("newfile.txt", "r") as f:
#     f.write("Kumar\n")
#     f.write("Sarthak\n")
#     print("File closed after writing:", f.closed)  # Check if the file is closed after the with block
# print("File closed after writing:", f.closed)  # Check if the file is closed after the with block



# f1 = open("download.jpg","rb") #open file in read binary mode
# f2 = open("images.jpg","wb") #open file in write binary mode
# data = f1.read() #read the data from file
# f2.write(data) #write the data to file

# import csv
# f = open("data.csv", "a", newline="")  
# a = csv.writer(f)  # Create a CSV writer object
# # a.writerow(["Name", "ID", "Mobile Number"])  # Write a row to the CSV file
# id = int(input("Enter ID: "))
# name = input("Enter Name: ")
# mobile = input("Enter Mobile Number: ")
# a.writerow([name, id, mobile])
# f.close()



# accept input from user : rollno, name, mobileno, p1,p2,p3, email  calculate total marks and percentage condition if user pass in all subject so save pass else save fail and passing marks is 40 
# import csv

# f = open("student_data.csv", "a", newline="")
# a = csv.writer(f)

# rollno = input("Enter Roll Number: ")
# name = input("Enter Name: ")
# mobileno = input("Enter Mobile Number: ")
# p1 = int(input("Enter Marks for Subject 1: "))
# p2 = int(input("Enter Marks for Subject 2: "))
# p3 = int(input("Enter Marks for Subject 3: "))
# email = input("Enter Email: ")

# total_marks = p1 + p2 + p3
# percentage = (total_marks / 300) * 100

# if p1 >= 40 and p2 >= 40 and p3 >= 40:
#     status = "Pass"
# else:
#     status = "Fail"

# print("Total Marks:", total_marks)
# print("Percentage:", percentage)
# print("Status:", status)
# a.writerow([rollno, name, mobileno, p1, p2, p3, email, total_marks, percentage, status])
# f.close()

import sys
class Queue:
    def __init__(self, Queuesize):
        self.queuesize = Queuesize
        self.myQueue = []
        
    def isFull(self):
        if len(self.myQueue)==self.queuesize:
            return True
        else:
            return False
        
    def isEmpty(self):
        if self.myQueue ==[]:
            return True
        else:
            return False
    
    def enQueue(self, value):
        if not self.isFull():
            self.myQueue.append(value)
        else:
            print("Queue is full")
            
            
    def display(self):
        if not self.isEmpty():
            print("Queue elements are:", self.myQueue)
        else:
            print("Queue is empty")
            
    def deQueue(self):
        if not self.isEmpty():
            print("Deleted element is:", self.myQueue.pop(0))
        else:
            print("Queue is empty")
            
    def deleteQueue(self):
        self.myQueue = []
        print("Queue deleted successfully")
        
    def peek(self):
        if not self.isEmpty():
            print("Peek element is:", self.myQueue[-1])
        else:
            print("Queue is empty")
            
    def rearpeek(self):
        if not self.isEmpty():
            print("Rear element is:", self.myQueue[-1])
        else:
            print("Queue is empty")
            
            
    def frontpeek(self):
        if not self.isEmpty():
            print("Front element is:", self.myQueue[0])
        else:
            print("Queue is empty")
    
            
size = int(input("Enter the size of the queue: "))
q = Queue(size)
while True:
    print("1. enQueue")
    print("2. display")
    print("3. deQueue")
    print("4. frontpeek")
    print("5. Delete Queue")
    print("6. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        value = int(input("Enter the value to add in queue: "))
        q.enQueue(value)
        
    if choice == 2:
        q.display()
        
    if choice == 3:
        q.deQueue()
    
    if choice == 4:
        q.frontpeek()   
    
    if choice == 5:
        q.deleteQueue()
    if choice == 6:
        sys.exit()
        
