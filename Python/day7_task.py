n=5
for i in range(n):
    for j in range(n):
        if j==0 or i==n//2 or j==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

print()
n=5
for i in range(5):
    for j in range(5):
        if j==0 or i ==0 and j<=3 or i==n//2 and j<=3 or i==n-1 and j<=3 or i==1 and j==n-1 or i==3 and j==n-1:
            print("*", end=" ")
        else:
            print(" ",end=" ")
    print()

print()
n=5
for i in range(5):
    for j in range(5):
        if j==0 or i ==0 and j<=3 or i==n//2 and j<=3  and j<=3 or i==1 and j==n-1:
            print("*", end=" ")
        else:
            print(" ",end=" ")
    print()

