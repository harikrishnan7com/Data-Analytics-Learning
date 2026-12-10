n=5
for i in range(n):
    for j in range(i,n-1):
        print(' ', end=" ")
    for i in range(i+1):
        print("*", end=" ")
    print()
        
        
print()
n=5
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

print()

n=5
for i in range(n):
    for j in range(i):
        print(' ',end=" ")
    for i in range(i-1,n-1):
        print('*',end=" ")
    print()


print()

n=5
for i in range(n):
    for j in range(i-1,n+1):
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

n=5
for i in range(n):
    for j in range(i-1,n+1):
        print(" ",end=" ")
    for i in range(i+1):
        c=i+1
        print(c,end=" ")
    for i in range(i):
        c=i+1
        print(c,end=" ")
    print(" ")