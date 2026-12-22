"""#List
a=[9,1,2,8,4,5,3]
print(a)
b=["abc",1,4.5,]
print(b)
a.append(6)
print(a)
print(a.append(7))

a.remove(6)
print(a)
a.insert(3,100) # insert on order wise
print(a)

a.pop() # remove last element
print(a)

a.extend(b)
print(a)

print(a.count(1))

print(a.index(3))


print(sum(a))
print(min(a))
print(max(a))
print(len(a))
a.sort(reverse=True)
print(a)

b=a.copy()
print(b)

a=[1,2,3,4,5,6,7,8,9,10]
print(a)

b=[]
for i in a:
    if i%2==0:
        b.append(i)
print(b)

c=["apple","abcdefg","orange"]
print(max(c))
print(min(c))"""