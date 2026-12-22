
#1)check if a number is even or odd
a=int(input("Enter a number:"))
if a%2==0:
    print("Even number")
else:
    print("Odd number")

#2)check if a number is positive or negative
b=int(input("enter a number:"))
if b>0:
    print("Positive number")
elif  b<0:
    print("Negative number")
else:
    print("not a number")

#3)if age is greater than 18, print  "Eligible to vote"
c=int(input("enter a number:"))
if c>=18:
    print("Eligible to vote")
else:
    print("Not Eligible to vote")

#4)if marks are greater than 35, print "Pass", else print "fail"
d=int(input("enter a number:"))
if d>=35:
    print("Pass")
else:
    print("fail")

#5)find the largest of 2 number
e=int(input("enter a number:"))
f=int(input("enter a number:"))
if e>f:
    print(e,"e is the largest number")
elif f>e:
    print(f,"f is the largest number")
else:
    print(none)

#6)find the largest of 3 number
g=int(input("enter a number:"))
h=int(input("enter a number:"))
i=int(input("enter a number:"))
if g>h:
    print(g,"g is the largest number")
elif h>i:
    print(h,"h is the largest number")
elif i>g:
    print(i,"i is the largest number")

#1)print number form 1 t0 10
j=10
for i in range(j):
    print(i)
print()
#2)print number from 10 to 1 in reverse
k=10
for i in range(k):
    i-=k
    print(i)

#3)print even numbers from 1 to 20
l=int(input("enter a number:"))
for i in range(l):
    if i%2==0:
        print(i)

#4)print odd number from 1 to 20
m=int(input("enter a number:"))
for i in range(m):
    if i%2==1:
        print(i)

#5)print the multiplication table of 5
n=10
for i in range(n):
    o=n*i
    print(o)

#6)print the sum of numebr from 1 t0 10
p=int(input("enter a number:"))
for i in range(p):
    sum=i+i
    print(sum)

#7)print all number in a list
q=[1,2,3,4,5,6,7,8,9,0]
print(q)

#8)print your name in 5 times
s=str(input("enter a name:"))
r=5
for i in range(r):
    print(s)