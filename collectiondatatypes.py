#LIST

fruits = ['apple','banana','mango']
print(fruits)

# Adding an element
fruits =['apple','banana','mango']
fruits.append('orange')
print(fruits)
  

#Removing an element
fruits =['apple','banana','mango','grapes']
fruits.remove('banana')
print(fruits) 

#changing a element
fruits = ['apple','banana','mango','grapes']
fruits[1] ='grapes'
print(fruits) 


#Access elements from a list
fruits =['apple','banana','mango','grapes','orange']
print(fruits[0])  #First fruit
print(fruits[-1]) #Last fruit 




#Sort the list
numbers =[5,2,9,1,7]
numbers.sort()
print(numbers)



#TUPLE

dimensions = (10,20,30)
print(dimensions)   


colours =('blue','black','orange','white','pink')
print(colours)


#Access element in a tuple
colours = ('red','blue','green','yellow','black')
print(colours [0])  #First colour
print(colours[-1])  #Last colour


colours = ('red','blue','green')
colours[0] = 'pink'
print(colours)
    
    
    
    
    
    
    
#Check if an element is present

colors =['blue','black','red']
if 'pink' in colors:
    print("pink are in the list")
else:
    print("pink are not in the list") 




#Tuple question

fruits =('apple','banana','mango')
if 'mango' in fruits:
    print("present")
else:
    print("not present") 




fruits = ('apple','banana','mango','grapes','orange')
print(fruits[0])
print(fruits[2])
print(fruits[-1])
print(fruits[-2])



#Slice from begging upto index 3

fruits = ('apple','banana','mango','grapes','orange')
print(fruits [:3])



#Slice from index 2 to end

fruits = ('apple','banana','mango','grapes','orange')
print(fruits[2:])


#Step slicing: Every second element

fruits = ('apple','banana','mango','grapes','orange')
print(fruits[::2]) 



#Reversing tuple

fruits = ('apple','banana','mango','grapes','orange')
print(fruits[::-1])



#COUNT METHOD
num = (1,2,3,2,1,2)

count_2 = num.count(2)
print(count_2)


#INDEX METHOD
fruits = ('apple','banana','mango','apple')
index_apple = fruits.index('apple')
print(index_apple)


#SET
unique_numbers ={1,2,3,4,2,1}
print(unique_numbers)


# Adding elements
unique_numbers ={1,2,3,2,1}
unique_numbers.add(5)
print(unique_numbers) 


#Removing Elements
unique_numbers = {1,2,3,2,1}
unique_numbers.remove(2)
print(unique_numbers) 



#DICTIONARY
student ={
    'name':'John',
    'age': 20,
    'grade':'A',
}
print(student) 



#Acces value by key
student ={
    'name':'John',
    'age': 20,
    'grade':'A',
}
print(student['name'])


#Add new key-value

student ={
    'name':'John',
    'age': 20,
    'grade':'A',
}
student ['course'] = 'CS'
print(student)