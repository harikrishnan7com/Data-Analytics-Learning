#for loop
#while loop
#break
#continue
#pass


"""
name=["hari","krishnan","ramesh","suresh"]
for n in name:
    print(n.upper())

correct_pin='1234'
entered_pin=''

while entered_pin != correct_pin:
    entered_pin=input("enter your correct pin:")

print("access granted")

name=[1,2,3,4,6,7,8,9,5,10]
for i in name:
    if i==5:
        break
    print(i)


n=[10,-4,8,-8,22]
for num in n:
    pass #placeholder future logic implementation


count=5

while count>0:
    print(f"Countdown:{count}")
    count-=1

print("Time's up! ")

"""

items=[]

while True:
    item = input("Add item (type 'done' to finish): ")
    if item.lower() == "done":
        break
    items.append(item)

print("Items in cart:", items)