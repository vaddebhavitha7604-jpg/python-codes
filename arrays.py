#create inter array
import array
num= array.array([1,2,3,4, 5,])




#FLOAT ARRAYS
import array
floats =array.array('f',[1.1,2.2,3.3])
print(floats)



#Slicing Arrays
import array
nums = array.array('I',[10,20,30,40,50]) 
print(num[1:4])
print(num[0:])
print(num[::-1]) 
print(num[1:])
print(num[::-2])



#Accesing elements
import array
nums = array.array('i',[10,20,30,40])
print(num[0])





#Adding element
import array
num = array.array('i',[1,2,3])
num.append(4)
print(num)



#Insert
import array
nums =array.array('i',[1,2,3,5])
nums.insert(1,10)
print(nums)


#Removing element
import array
num = array.array('i',[1,10,2,3,4])
nums.remove(10)
print(nums)


#1.Question: create an array of integers and print the first element and the last element using indexing
import array
num=array.array('i',[1,2,3,4,5,6])
print(num[0])
print(num[-1])


#2.Question: print the element from index
import array
num = array.array('i',[1,2,3,4,5,6])
print(num[2:5])


#3.Question
import array
num=array.array('i',[1,2,3,4,5,6])
print(num[-1])
print(num[-2])
print(num[-3])
print(num[-4])
print(num[-5])


# #4.Question
import array
num = array.array('i',[1,2,3,4,5,6])
print(num[1::2])

#5.Question
import array
nums = array.array('i',[5,10,15,20,25,30])
print(nums[:4])
slice_arr=nums[:4]
#calculate the sum using a loop 
sum=0
for number in slice_arr:
    sum+=number
print(sum)


#6.Question 
import array
num = array.array('i',[1,2,3,4,5,6])
print(num[::-1])



import array
num = array.array('i',[1,2,3,4,5,6])
print(len(num))


import array
num =('i',[1,2,3,4,5,6])
print(sum(num))


import array
num = array.array('i',[1,2,3,4,5,6])
print(max(num))


import array
num = array.array('i',[1,2,3,4,5,6])
print(min(num))
