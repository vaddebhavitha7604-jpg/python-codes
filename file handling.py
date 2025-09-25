f =open("data.txt","w")
f.write("Hello,python!\n")
f.close()

#writelines
f=open("data.txt","w")
f.writelines(["line1\n","line2\n","line3\n"])
f.close()

#Read
f=open("data.txt","r")
print(f.read())
print(f.read(5))
f.close()
