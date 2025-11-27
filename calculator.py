num1 = int(input("enter first number: "))
num2 = int(input("enter second number: "))
operation =input("enter operation: ")


if operation =="+":
    print(num1+num2)

elif operation=="-":
    print(num1-num2)
elif operation=="/":
    print(num1/num2)
elif operation =="x":
    print(num1*num2)
  
else:
    print("error")