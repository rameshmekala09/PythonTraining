import sys

name='Ramesh'
location='Hyderabad'
profession='IT'

a=10
b=5
c=2

print(a+b)
print(a-b)
print(a+b-c)
print(a*b-c)
print(a)


print("NAME:",name)
print("LOC:",location)
print("Profession:",profession)

print("Hello, World!")
subjects=['telugu','emglish','Mathematics']
Servers=["MSSQL01","MSSQL02","MSSQL03","MSSQL04"]
print(subjects)
print(Servers)
print(sys.version)

SER_NAME=input("Enter your server name: ")
DB_NAME=input("Enter database name: ")
port=int(input("Enter your port: "))
print("------Database Server details ------------")
print("server name :", SER_NAME)
print("Databae :", DB_NAME)
print("Port is :", port)



name1=input("Enter your name: ")
print("Welcome", name1)
age=int(input("Enter your age:"))
#print("AGE:",age)
if age>=18:
    print(name1, "is eligible for voting")
else:
    print(name1, "is not eligible for voting")

    print("this is my first commit")


 