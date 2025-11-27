
age= int(input("enter your age: "))
matriculation_status = input("enter your matriculation status: ")
if age >= 18 and matriculation_status == "yes":
  print("you can apply for admission")
else:
 print("you cannot apply for admission")

# loops
x = 0
while (x < 5):
    x+= 1 
    print(x)
    
    

# while loop
x=0
while (x<=10):
  if (x %2==0):
    print(x)
    x+=1
   


days =["mon","tue","wed","thu","fri","sat","sun"]        
for d in days:
    if d =="fri":

        print("give me my bottle")
        break

    print(d)  

days =["mon","tue","wed","thu","fri","sat","sun"]
for d in days:
    if d =="tue":
        continue
    print(d)

num =[1,2,3,4,5,6,7,8,9,10]
for i in num:
  if i//2==i/2:
    continue
  print(i)



for num in range(1,20):
    if (num &  1) == 1:
       continue
    print(num)


