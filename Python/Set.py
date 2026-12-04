#set is unordered

a=["hari","krish","nan"]

print(a[1])
print(a[1])

b=set(a)
print(b)


uber_cities1={"chennai","banglore","mumbai"}

"""unique_cities=set(uber_cities1)
print(unique_cities1)"""

uber_cities2={"banglore","delhi","hyd"}

print(uber_cities1.union(uber_cities2))
print(uber_cities1.intersection(uber_cities2))
print(uber_cities2.difference(uber_cities1))

uber_cities2.add("karur")
print(uber_cities2)

uber_cities2.remove("hyd")
print(uber_cities2)

#print(uber_cities1[1]) # not indexing

my_set={1,2,3}
my_set.remove(2)
my_set.add(99)
print(my_set)
my_set.remove(3)
print(my_set)

my_set.discard(8)
print(my_set)

