#Handling zero division error
# try:
#     X=10/0
# except:
#     print("X cannot divide by zero")
# finally:
#     print("program ended")


#Multiple Exceptions
# try:
#     num=int("abc")
#     result=10/0
# except:
#     print("X invalid number")
#     print("X cannot divide by zero")
# finally:
#     print("Done")

    
#catch any exception
try:
    f=open("data.txt")
except Exception as e:
    print("Error:", e)
finally:
    print("File handling attempted")

    