def add(num1,num2):
    print(num1,"+",num2,"=",num1+num2)
def sub(a,b):
    print(a,"-",b,"=",a-b)
def mul(a,b):
    print(a,"*",b,"=",a*b)
def div(a,b):
    print(a,"/",b,"=",a/b)

print("welcom to calculator")
print("Enter your choice\n1.Addition\n2.Subtraction\n3.Multiplication\n4.Division")
choice=int(input())
num1=int(input("Enter your number"))
num2=int(input("Enter anothere munber "))

if choice==1:
    add(num1,num2)
elif choice ==2:
    sub(num1,num2)
elif choice==4:
    div(num1,num2)
else:
    print("Invalid choice")