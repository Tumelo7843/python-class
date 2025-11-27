
import math
import os
import datetime
import random
import statistics

# print math numbers
sqrt_Number= math.sqrt(25)
print(sqrt_Number)

print(math.sin(0))
print(math.cos(0))
print(math.tan(0))
print(math.radians(180),'\n************************')

#
x = os.listdir()
y = os.getcwd()
print(y)
# os.mkdir('C:/Users/MLAB - KIMBERLEY/Downloads/Alpha')
# print('Directory Created Successfully')
# os.remove('C:/Users/MLAB - KIMBERLEY/Downloads/Alpha')
# print('File Deleted Successfully')
# print(os.cpu_count())
# os.system('date')
# os.startfile('C:/Users/MLAB - KIMBERLEY/Downloads/TUMELO BOKOTE LATEST CV.pdf')
print(x,'\n*****************')




# display todays date and time
today = datetime.date.today()
month = datetime.date.today().month
day = datetime.date.today().day
time = datetime.datetime.now().time()
year = datetime.date.today().year
print(today)
print(month)
print(day)
print(time)
print(year,'\n***************')
# random

print(random.randrange(1,10))
print(random.randint(1,10),'\n****************')

# statistics
number = [1,2,3,4,5,6,7,8,9]
print(statistics.mean(number))
print(statistics.median(number))
print(statistics.mode(number))

