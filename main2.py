def add(a,b): #parameters
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b

while True:
    print("1.add")
    print("2.sub")
    print("3.mul")
    print("4.div")
    print("5.exit")
    choice=int(input("enter your choice:  "))
    if choice==1:
        a=int(input("enter first number:  "))
        b=int(input("enter second number:  "))
        sum=add(a,b)
        print(sum)
    elif choice==2:
        a=int(input("enter first number:  "))
        b=int(input("enter second number:  "))
        subtract=sub(a,b)
        print(sum)
    elif choice==3:
        a=int(input("enter first number:  "))
        b=int(input("enter second number:  "))
        product=mul(a,b)
        print(sum)
    elif choice==4:
        a=int(input("enter first number:  "))
        b=int(input("enter second number:  "))
        quotient=div(a,b)
        print(sum)
    elif choice==5:
        break
    else:
        print("invalid choice")