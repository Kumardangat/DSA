# # postional arguments 
# def msg(username, password):
#     print("username:", username)
#     print("password:", password)    

# msg("admin","admin123")#calling function with positional 

# # keyword arguments
# def msg(username, password):
#     print("username:", username)
#     print("password:", password)    

# msg(username="admin", password="admin123")


#default arguments
# def city(cityname):
#     print("city name:", cityname)
# city("Mumbai")#calling function with default argument


# variable length argument
# def cityname(*citynames):
#     print(citynames)
    
# cityname("Mumbai", "Pune", "Delhi")#calling function with variable length argument

def arithamatic(a,b):
    add = a+b
    sub = a-b
    mul = a*b
    div = a/b
    return add,sub,mul,div
print(arithamatic(10,5))#calling function with return statement