#  Module is simply a regular python file that may contain executable statements, user-defined functions, classes, variables, or other imported modules.



import datetime
import math

# pip modules
import camelcase

# # **********time
# today = datetime.date.today()
# month = datetime.date.today().month
# day = datetime.date.today().day
# time = datetime.datetime.now().time()
# year = datetime.date.today().year

# print(today)
# print(month)
# print(day)
# print(year)
# print(time)

# # **********math

# print(math.sqrt(25))
# print(math.sqrt(9))
# print(math.sqrt(64))
# print(math.pi)
# print(math.e)
# print(math.sin(0))
# print(math.cos(0))
# print(math.tan(0))
# print(math.degrees(math.pi))
# print(math.radians(180))

# pip install

c = camelcase.CamelCase()
text ="hello world"
print(c.hump(text))