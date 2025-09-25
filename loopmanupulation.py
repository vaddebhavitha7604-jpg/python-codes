for num in range(1,100):
    if num% 5==0:
        print(f"found it! the first number divisible by 2 is {num}")
        break


for number in range(1,10):
    if number==5:
        print("breaking the loop at number 5")
        break
    print("number:",number)
    
    
for num in range(1,11):
 if num%2==0:
     print("break the loop at num 2") 
     break 
print(num)




number =[1,2,3,4,5]
for num in number:
    if num%2==0:
        print("First even number found:",num)
        break
    else:
        print("no even number found") 
 
 
 
#user input  simulation
while True:
    user_input =input("Enter name 'bhavitha'to stop:")
    if user_input =='bhavitha':
        print("corect")
        break
    else:
        print("incorrect") 
        
        
    
#Continue
for num in range (1,6):
    if num==3:
        print("skipping number3")
        continue
    print(num)
    
    
    
    
numbers=(1,-2,-5,-3,-8,3,6,8,5)
for num in numbers:
    if num<0:
        continue
    print(num) 
    
    

numbers = (1,3,6,5,8,9,10)
for num in numbers:
    if num%3==0:
        continue
    print(num)
    

#PASS
for number in range(1,4):
    if number==2:
        pass
    print("number:",number)

