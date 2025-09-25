#List->tuple
my_list = [1,2,3,4]
my_tuple = tuple(my_list)
print(my_tuple) 


#tuple->list
my_tuple = (5,6,7)
my_list = list(my_tuple)
print(my_list)

 
#List->set
my_list =[1,2,2,3,3,4]
my_set = set(my_list)
print(my_set)


#Set->list
my_set ={10,20,30}
my_list =list(my_set)
print(my_list)


#Dictionary->list of keys
student ={'name':'John','age':20,'grade':'A'}
keys_list = list(student.keys())
print(keys_list)


#Dictionary->list of values
student ={'name':'John','age':20,'grade':'A'}
value_list =list(student.values())
print(value_list)


#Dictionary->list of items(tuples of key values pairs)
student ={'name':'John','age':20,'grade':'A'}
items_list = list(student.items())
print(items_list)
