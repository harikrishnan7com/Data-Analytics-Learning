a=10
b=5
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)
print(a**b)
print(a // b)

x=5
y=10

print(x==y)
print(x!=y)
print(x>y)
print(x<y)
print(x>=y)
print(x<=y) 

g=True
h=False

print(g and h)
print(g or h)
print(not g)

amount=1200
tax=amount*0.18
total=amount + tax
print(total)
if total>1000:
    discount=total*0.10
    total -= discount
print(total)
"""
#ternary operator
age=65
student='yes'

if age>=60 or student=='yes': # this is a conditional block
    print("yes discount")
else:
    print("no discount")
"""