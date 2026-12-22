"""a=10
b=20
c=a+b  # Get two numbers and print their addition
print(c)"""

"""a=10
b=20
c=a+b       #Get two numbers and perform addition, subtraction, multiplication and division.
d=a-b
e=a*b
f=a/b
print(c,d,e,f)"""

"""a=int(input("enter a number:"))
if a%2==0:
    print("even")       #Get a number and check whether it is even or odd
else:
    print("odd")"""

"""a=int(input("enter a number:"))
b=int(input("enter a number"))
if a>b:
    print(a,"a is greater")     #Get a number and check whether it is even or odd
else:
    print(b,"b is a greater")"""

"""a = int(input("enter a number"))
b= int(input("enter a number"))
if a==b:
    print("a is equal to b ")       #Get two numbers and check whether they are equal
else:
    print("a is not equal to b")"""


"""a=int(input("enter a number"))

if a>=0:
    print("it is positive number")      #Get a number and check whether it is postive or negative
elif a<0:
    print("it is  a negative number")
else:
    print ("not a number")"""

"""a=int(input("enter a number:"))
if a>=18:
    print("eligible to vote")       #Get a person's age and check voting eligibility
else:
    print("not eligible")"""


"""a=int(input("enter a number"))
if a%3==0 and a%5==0:
    print(a,"it is divisible by 3 and 5")       #Get a number and check whether it is divisble by both 3 and 5
else:
    print(a,"it is not divisible")"""

"""a=int(input("enter a number:"))
b=int(input("enter a number:"))
c=int(input("enter a number:"))
if a>b:
    print(a,"a is the largest number")
elif a>c:
    print(a," a is the largest number")     #Get three numbers and find the largest number
elif b>c:
    print(b,"b is the largest number")
elif c>a:
    print(c,"c is the largest number")
else:
    print("not a number")"""

"""a=int(input("enter a number:"))
if a>=10 and a<=100:
    print("it is between 10 to 100")        #Get a number and check whether it is between 10 and 100
else:
    print("it is not in between")"""

"""a=int(input("enter a number"))
b=a*a
c=a*a*a             #get a number and find its square and cube
print(b,c)"""


"""mat=int(input("enter a maths mark:"))
com=int(input("enter a computer mark:"))
phy=int(input("enter a physics marks:"))    #get marks in three subjects and calculate the total and average
total=mat+com+phy
avg=mat+com+phy/3
print(total,"it is three subject mark")
print(avg, "it is three subject average mark")"""

"""a=int(input("enter a number:"))
if a%2==0 or a%7==0:
    print("it is divisible by 2 and 7")         #check whether a number is divisble by 2 or 7
else:
    print("it is not divisible ")
"""

"""a=10
b=20
                #swap two number using a third variable
temp=a
a=b
b=temp
print(a,b,temp)"""

"""a=10
b=20
c=10
temp=a      #swap two number without using a third number
a=b
b=c
c=temp
print(a,b,c,temp)"""

#printing patterns
#pattern 1

print()
"""n=5
for i in range(n):
    for j in range(i+1):
        print('*',end=" ")
    for i in range(i,n-1):
        print(' ',end=" ")
    print()

print()
n=5
for i in range(n):
    for j in range(i-1,n-1):
        print('*',end=" ")
    for i in range(i):
        print(' ',end=" ")
    print()

print()"""
n=5
for i in range(n):
    for j in range(i+1):
        print('*',end=" ")
    for i in range(i,n-1):
        print(' ',end=" ")
    for i in range(i):
        print("*",end=" ")
    print()

print()
n=5
for i in range(n):
    for j in range(i,n):
        print(" ",end=" ")
    for i in range(i+1):
        print("*",end=" ")
    for i in range(i):
        print("*",end=" ")
    print()

print()
"""n=5
for i in range(n):
    for j in range(i-1,n-1):
        print("*",end=" ")
    for i in range(i):
        print("*",end=" ")
    for i in range(i):
        print(" ",end=" ")
    print()"""

"""n=5
for i in range(n):
    for j in range(i,n+1):
        print(" ",end=" ")
    for i in range(i+1):
        c=i+1
        print(c,end=" ")
    for i in range(i):
        c=i+1
        print(c,end=" ")
    print(" ")"""