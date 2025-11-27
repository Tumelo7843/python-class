# functions are block of code that excutes action 
# function can be re-used
# function can only run when you call it


def sayHello():
  print("hi there im learning python functions")

def greeting(name):
  print(f'hello {name}')

sayHello()
greeting("tumelo")
greeting("kabelo")
greeting("gali")

# add function
def getSum(x,y):
  z=x+y
  return z
total = getSum(30,70)
print(total)

# subtract function
def getDiff(a,b):
  c=a-b
  return c
total = getDiff(100,70)
print(total)

# multiply function
def multiply(a,b):
  c=a*b
  return c
total = multiply(100,70)
print(total)

# devide function
def divide(a,b):
  c=a/b
  return int(c) 
total = divide(100,50)
print(total)