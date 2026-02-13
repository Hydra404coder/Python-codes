#==============================================================
#                 PYTHON INPUT 
#==============================================================

value = input("Enter something: ")

name = input("Enter your name: ")
print("Hello,", name)

#==============================================================
#                 PYTHON INPUT INT AND FLOAT
#==============================================================

age = int(input("Enter your age: "))
print("You are", age, "years old.")

price = float(input("Enter price: "))
print("Final Price =", price)

#==============================================================
#                 MULTIPLE INPUT IN A LINE 
#==============================================================

a, b = map(int, input("Enter two numbers: ").split())
print(f"{a},<---and u entered--->{b}")

x, y, z = map(float, input("Enter three decimals: ").split())
print(x,"<-crazy and 2nd no ->" ,y,"and 3rd no ->", z)

#==============================================================
#                 TAKING LIST INPUT
#==============================================================

nums = list(map(int, input("Enter numbers: ").split()))
print(nums)

words = input("Enter words: ").split()
print(words)

#==============================================================
#                 TAKING COMMA-SEPARATED INPUT
#==============================================================

data = input("Enter values: ").split(",")
print(data)

#==============================================================
#                 ADVANCED: EVAL() FUNCTION
#==============================================================

x = eval("10 + 20")
print(x) 

expr = input("Enter expression (ex: 10+5*2): ")
result = eval(expr)
print("Result =", result)

lst = eval(input("Enter a list: "))


lst = eval(input("Enter a list: "))
print(lst)

#==============================================================
#                 USING input() WITH CONDITIONALS
#==============================================================

name = input("Enter name: ")
if name == "admin":
    print("Welcome Admin!")
else:
    print("Hello User!")

#==============================================================
#                USING strip(), lstrip(), rstrip()
#==============================================================
text=str(input("Enetr string "))
print(text.strip())   # "hello world"
print(text.lstrip())  # "hello world   "
print(text.rstrip())  # "   hello world"


#==============================================================
#               STRING INPUT CLEANING
#==============================================================

s = input("Enter text: ").lower()
print("Cleaned text =", s)

#==============================================================
#               JOIN FUNCTION (opposite of split)
#==============================================================

words = ["Python", "is", "awesome"]
sentence = " ".join(words)
print(sentence)

#==============================================================
#              12) REPLACE FUNCTION
#==============================================================

text = "I like Java"
text = text.replace("Java", "Python")
print(text)



#==============================================================
#         CHECK FUNCTIONS (isnumeric, isalpha, isalnum)
#==============================================================

print(s.isalpha())   # a-z only
print(s.isnumeric()) # 0-9 only
print(s.isalnum())   # a-z + 0-9


#==============================================================
#         program-refer statement 
#==============================================================

"""
**PROBLEM DESCRIPTION**
You are given a list of numbers. Your task is to find the *mode* of the list.
 The **mode** is the number that appears the *most number of times*.

Examples:
- [2, 4, 2, 3, 5] → Mode is 2 (because 2 appears twice)
- [1, 2, 3, 4, 5] → No mode (all numbers appear once)

⚠ IMPORTANT RULES:
1. Input first contains the number of elements `n`.
2. Next `n` lines contain the elements.
3. If all numbers appear only once, print:
      The mode of the array is none
4. Otherwise print:
      The mode of the array is
      <number>

Assume:
- Maximum 20 elements
- There will be **either 1 mode or no mode** (never multiple modes)

------------------------------------------------------------
 SAMPLE INPUT 1
Enter the number of elements in the array
5
Enter the elements in the array
2
4
1
3
5

SAMPLE OUTPUT 1
The mode of the array is none

------------------------------------------------------------
 SAMPLE INPUT 2
Enter the number of elements in the array
5
Enter the elements in the array
2
4
2
3
5

 SAMPLE OUTPUT 2
The mode of the array is
2
"""

size = int(input("Enter size: "))
arr = []

for i in range(size):
    arr.append(int(input()))

maxcount = 0
mode = None

for i in range(size):
    count = 0
    for j in range(size):   # compare with ALL elements
        if arr[i] == arr[j]:
            count += 1

    if count > maxcount:
        maxcount = count
        mode = arr[i]

if maxcount == 1:
    print("The mode of the array is none")
else:
    print("The mode of the array is")
    print(mode)

#==============================================================
#                  lists program
#==============================================================

"""
bag1-> apple,mango, water,sweet
bag2->water,apple,chips,mango 
  make it into one list remove duplicate, and sort the data 
  in ascending order.
"""

bag1 = input("Enter bag1 items: ").split()
bag2 = input("Enter bag2 items: ").split()

combined = bag1 + bag2
result = sorted(set(combined))

print(result)

#==============================================================
#                  lists program
#==============================================================

#count of chars in value stringgg

value = input("Enter something: ")

count_dict = {}

for ch in value:
    if ch in count_dict:
        count_dict[ch] += 1
    else:
        count_dict[ch] = 1

print(count_dict)





#swappp keys and values 

n = int(input("Enter number of key-value pairs: "))

d = {}
swapp={}

for i in range(n):
    key = input("Enter key: ")
    value = input("Enter value: ")
    d[key] = value

print(d)

for key,value in d.items():
    swapp[value]=key

print(swapp)

#---------------------------------------------------------------------------------------------------------------------------

"""
bag1-> apple,mango, water,sweet
bag2->water,apple,chips,mango 
  make it into one list remove duplicate, and sort the data 
  in ascending order.
"""

bag1 = input("Enter bag1 items: ").split()
bag2 = input("Enter bag2 items: ").split()

combined = bag1 + bag2
result = sorted(set(combined))

print(result)

#--------------------------------------------------------------------------------------------------------


"""
Design a Class Car  and 
initilize the value using constructor
name,speed,model  

create a accelerate() and break() method 
   accelerate -> it will increase the speed by 5 
   break -> It will decrease the speed by 5.
   getSpeed -> display the current speed of the car. 

  call accelerate and break multiple times and show the currentspeed. 
  Note:-
  ----- 
     speed should not be go negative. 
"""
class Car:
    def __init__(self,name:str,speed:int,model:str):
        self.name=name
        self.speed=speed
        self.model=model
    def accelerate(self):
        self.speed=self.speed+10
        print(self.speed)
    def breaks(self):
        self.speed=self.speed-5
        if self.speed<0:
            self.speed=0
    def getspeed(self):
        print(self.speed)

car=Car('Tesla',1000,'As3by')
car.getspeed()
car.breaks()
car.getspeed()
car.accelerate()
car.getspeed()

    
    

    

def validateAge(age):
    if(age<18):
        raise LessAgeException("invalid age, less than 18")
    elif(age>50 and age<100):
        raise MoreAgeException("age is more than 50")
    elif(age>100):
        raise bruh("arnt u dead yet ")
    print(f"You are Eligible {age} ")
    
#==============================================================
#                  Exception
#==============================================================

class bruh(Exception):
    pass

class LessAgeException(Exception):
    pass 

class MoreAgeException(Exception):
    pass 
age=int(input("Enter yoyr age\n"))
try:
  validateAge(age)
except LessAgeException as l:
   print(l) 
except MoreAgeException as m:
    print(m)
except bruh as k:
    print(k)

#==============================================================
#                  Exception checks
#==============================================================



"""
Task:-
-------- 
   take first and lastname from userinput, 
   create a validate method,  
   
   validation rules:
     a. firstname and lastname length must be more than 3 
     b. firstname and lastname should have only character 
     if any of the condition fails , raise you own custome 
     exception 
        eg: InValidNameLengthException --> length must be more than 3 
            InValidNameException --> only character is allowed 

     if validation passes, display the firstname and lastname  
"""
fname=input("Enter your First Namee:\t\t")
lname=input("Enter your last name\t\t")
fint=len(fname)
lint=len(lname)

def fun(fint,lint,fname,lname):
    if fint<3 or lint<3:
        raise Exception("Bro Seriously")
    if fname.isalpha==False or lname.isalpha==False:
        raise Exception("Bro not char exceptrion")
    else:
        print(f"correct name :{fname}-{lname}")

try:
    fun(fint,lint,fname,lname)
except Exception as e:
    print(e)

#==============================================================
#                  Numpy Array
#==============================================================


import numpy as np
a=np.array([1,2,3])#1-d array
print(a)
print(type(a))
print(a.shape)
print(np.sum(a))
print(np.max(a))

import numpy as np
a=np.array([[1,2,3],[3,4,5]])#2-d array
print(a)
print(type(a))
print(a.shape)
print(np.sum(a))
print(np.max(a))

import numpy as np
b=np.array([[1,2,3],[3,4,5],[7,8,9]])#3-d array
print(b)
print(type(b))
print(b.shape)
print(np.sum(b))
print(np.max(b))

b[0][1]=30

print(b)
print(np.count_nonzero(b))
subary=b[1:,1:2]
print(subary)

print("<----------------Indexing------------------->")
subary1=b[1:3,0:2]
print(subary1)
"""
[[3 4]
 [7 8]]
"""
zer0=np.zeros([2,3])
print(zer0)
"""
[[0. 0. 0.]
 [0. 0. 0.]]
"""

#==============================================================
#                  seat booking
#==============================================================

import numpy as np

"""
Create a 10*10 zero matrix
using index acess chnages values to booked -> ie,1
count->booked seats
count seat in particular row->3rd
"""

mtrx=np.zeros([10,10])
print(mtrx)
print("how many seats to book")
seats=int(input("Enter the number of seats "))
for i in range(seats):
    rw=int(input("Enter the row of the seat u wana book"))
    cl=int(input("Enter the cl of the seat u wana book"))
    mtrx[rw][cl]=1
    print(mtrx[rw])
print(mtrx)
print(np.count_nonzero(mtrx))


