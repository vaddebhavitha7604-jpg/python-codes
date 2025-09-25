def greet():
    print("welcome to python functions!")
greet()
    
    
#Passing parameters and arguments
def greet_user(name):
    print("Hello,",name)
greet_user("Bhavitha")


#FUNCTION ARGUMENTS TYPES

#Positional Arguments
def add(a,b):
    print(a+b)
add(5,10)


#Keyword Arguments
def introduce (name,age):
    print(f"My sister name is {name} and, she was {age} year old")
introduce(age=14, name = "jayashwitha")


#Default Arguments 
def greet (name ="Bhavitha"):
    print("Hello,",name)
greet()
greet("bittu")




