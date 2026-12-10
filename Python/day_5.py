target=50
num=int(input())
while num!=target:
    if num>target:
        print("too high")
    else:
        print("too low")
        num=int(input())
print("well done")      #while loop

for i in range(1,19):
     print(i)

for i in range(2,11,2):
    print(i)