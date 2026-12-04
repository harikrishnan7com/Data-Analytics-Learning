"""
def grade(name):
    print(f"Hello {name},welcome")
    
grade("hari")

def add(a,b):
    print(a+b)

add(10,20)

def added(a,b):
    return (a+b)

result=added(1,3)
print(result)

def add(a,b): # from another file with return function
    return(a+b)
    


def add(*args):
    total=0
    for num in args:
        total +=num
    return total

print(add( 1,2,3))
"""

def create_profile(**kwargs):
    print("user Profile")
    for key,value in kwargs.items():
        print(f"{key} : {value}")

create_profile(name="Hari",age=23, job="data analyst")
