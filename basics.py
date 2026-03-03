#variable

'''a=10
b=int("10")
c=a+b 
print(c)
print(type(a))'''

#input value

'''x=int(input("enter x value :"))
y=int(input("enter y value :"))
z=x+y
print(z)
'''

#task1 (get your name and age)then + address

'''name=input("Enter your Name :")
age=int(input("Enter your Age :"))
address=input("Enter your Address :")

print("My name is :",name)
print("My age is :",age)
print("My address is :",address)
'''

'''a=int(input())
b=int(input())
c=int(input())
d=a*b*c
e=a+b+c
f=d/e
print(f)'''

# task2 getting the score then print diveded by 10 
'''name=input()
score=int(input())
department=input()
print("My name is :",name)
print("My score is :",score/10,"/10")
print("My department is :",department)
'''

#IF Else , Boolean , Comparison Operators

'''if(True):             #True , False First letter should be CAPITAL 
    print("Pearl")
else:
    print("muthu")'''
 
'''if(False):
    print("Pearl")
else:
    print("muthu")'''

 #comparison

'''if("raja"=="rajaa"):
    print("comparision works")
else:
    print("comparision false")'''

#Task1

'''Pearl=input("Win or Lose?") 
if(Pearl=="win"):
    print("Pearl is getting stronger")
else:
    print("Pearl must need to improve his skill")
'''

#Task2

'''mark=int(input())
if(mark>35):
    print("pass")
else:
    print("fail")'''

#Task3

'''income=int(input("Income:"))
if(income<7000):
    print("Scholarship is eligible for this student ")
else:
    print("Scholarship is not eligible for this student")'''

'''a=11
print(a%2) ''' #To get remainder using this %

#Task4

'''a=int(input())
if(a%3 & a%5 == 0):
    print("Divisble by both 3 and 5")
else:
    print("Not divisible by both 3 and 5")'''

#Task5

'''a=int(input())
if(a%2==0):
    print("This number is Even :",a)
else:
    print("This number is Odd :",a)
'''

#Nested If , Elif



'''score =int(input())
if(score<35):
    print("Poor Student")
elif (score>35 and score<70):
    print("Average Student")
elif(score>70 and score<100):
     print("Above Average Student")
else:
    print("good Student")'''


#Take1

'''a=int(input("Enter A :"))
b=int(input("Enter B :"))

operation=input("add/sub/mul/div :")

if(operation=="add"):
    print(a+b)
elif(operation=="sub"):
    print(a-b)
elif(operation=="mul"):
    print(a*b)
elif(operation=="div"):
    print(a/b)
else:
    print("Invalid Operation")'''


#Task2

'''score=int(input())
if(score>=70):
    name=input("Enter your Name :")
    age=int(input("Enter your Age :"))
    department=input("Enter your Department :")
    print("You are Eligible")
else:
    print("You are Not Eligible ")'''
    


#For Loop

'''
for i in range(10,15):
    print(i)'''

#Task1

#print the 2 table using for loop

'''for i in range(1,11):
    print(i,"x 2 =",i*2)'''

#Task2 To get input and print using range function

'''a=int(input())
b=int(input())
for i in range(a+1,b):
    print(i)'''

#Task3 print the no of counts in the even no within the range

'''count=0
for i in range(1,11):
    if(i%2==0):
        count=count+1
print(count)'''

#Task4 

'''even_count = 0
odd_count = 0

for i in range(1, 11):
    if(i%2==0):
        even_count = even_count + 1
    else:
        odd_count = odd_count + 1

print("Even No:", even_count)
print("Odd No:", odd_count)'''


    
# For loop with List 


'''sum=0
for i in range(1,6):
    sum=sum+i
print(sum)
'''

 





































