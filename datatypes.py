#example for int data type
val1= int(input("Enter val1:"))
val2= int(input("Enter val2:"))
print("val1 + val2=",val1 + val2) #Addition
print("val1 - val2 =",val1 - val2)#Substraction
print("val1 * val2 =", val1 * val2) #Multiplicatin
print("val1 / val2 =", val1 / val2) #Division


# Example for string data type
# Concentration of two strings
first_name = input("Enter First Name: ")
last_name = input("Enter Last Name: ")
print("Full name:", first_name + last_name)

#String Repetition
print("Repeated name: ", first_name *3)

#String Slicing
print("Sliced Name (First 2 chars): ",first_name[:2])
  
#String length
print("Length of string:",len(first_name))

#String Conversion
print("String to Upper case:",first_name.upper())
print("String to Lower case:",first_name.lower())


#Swap Case
print("String swap case: ",last_name.swapcase())

