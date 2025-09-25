#Arrays problem
#1.Question: create an array of integers and print the first element and the last element using indexing
# import array
# num=array.array('i',[1,2,3,4,5,6])
# print(num[0])
# print(num[-1])


# #2.Question: print the element from index
# import array
# num = array.array('i',[1,2,3,4,5,6])
# print(num[2:5])


# #3.Question
# import array
# num=array.array('i',[1,2,3,4,5,6])
# print(num[-1])
# print(num[-2])
# print(num[-3])
# print(num[-4])
# print(num[-5])


# # #4.Question
# import array
# num = array.array('i',[1,2,3,4,5,6])
# print(num[1::2])

# #5.Question
# import array
# nums = array.array('i',[5,10,15,20,25,30])
# print(nums[:4])
# slice_arr=nums[:4]
# #calculate the sum using a loop 
# sum=0
# for number in slice_arr:
#     sum+=number
# print(sum)


# #6.Question 
# import array
# num = array.array('i',[1,2,3,4,5,6])
# print(num[::-1])



# #Functions problems

# #1.Question
# def multi(a,b):
#     print(a*b)
# multi(3,5)


# #2.Question
# num =int(input("Enter number"))
# def func():
#     if num%2==0:
#         print("Even number")
#     else:
#         print("Odd number")
# func()



# #3.Question
# num1 =int(input("Enter number1: "))
# num2 =int(input("Enter number2: "))
# num3 =int(input("Enter number3: "))
# numbers=num1,num2,num3
# def func():
#     print(max(numbers))
# func()



# #4.Question 
# name =str(input("Enter name: "))
# def func():
#     print(name[::-1])
# func()


# #5.Question
# num=int(input("Enter number: "))
# factorial=1
# for i in range(1,num+1):
#     factorial*=i
# def func():
#     print(factorial)
# func()



# #6.Question
# name = str(input("Enter name: "))
# def vowel():
#     vowels = "aeiouAEIOU"
#     count=0
#     for char in name:
#         if char in vowels:
#             count +=1
#     return count
# print(vowel())



# #1.Question
# num1 =int(input("Enter number1: "))
# num2 = int(input("Enter number2: "))
# print("num1+num2:",num1+num2)
# print("num1-nunm2:",num1-num2)
# print("num1*num2:",num1*num2)
# print("num1/num2:",num1/num2)

# #2.Question
# import array
# num= array.array('i',[1,2,3,4,5,6])
# print(sum(num))
# average=sum(num)/2
# print(average)

# #3.Question
# num1= int(input("Enter number1: "))
# num2= int(input("Enter number2: "))
# if num1==num2:
#     print("equal")
# else:
#     print("not equal")



#Questions

# import array
# num=array.array('i',[1,2,3,4,5,6])
# print(sum(num))
# average =sum(num)/2
# print(average)


#Question

# f = open("student.txt","w")
# f.write("Bhavitha\n")
# f.close()


#Question

# num=int(input("enter number: "))
# if num>=90:
#     print("Grade: A")
# elif num>=75:
#     print("Grade: B")
# elif num>=50:
#     print("Grade: C")
# else:
#     print("Fail")
    
    
#Question

# num=[1,2,3,4]
# def func():
#     print(sum(num))
# func()

#Question
# f=open("student.txt","w")
# f.writelines(["Bhavitha\n","Rangaswamy\n","Sujatha\n","Prashanth\n","Jayashwitha\n"])
# f.close()

