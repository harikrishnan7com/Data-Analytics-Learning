print("Hello")
print("HI")
a=10
b=20
print(a+b)
age=25
print(age, type(age))

price=20.00
print(price,type(price))

name='gowtham'
print(name,type(name))

is_active=True
print(is_active,type(is_active))
 
address=None
print(address,type(address))

def order():
    food="curd Rice"
    print("your order is :",food)

order()

def outer():
    x=10
    def inner():
        print(x)

    inner()

outer()

a=100
def show():
    print(a)

show()

user_id="gowtham12"

def homepage():
    print("welcome:",user_id)


def profile():
    print("welcome to the profile page:",user_id)

homepage()
profile()

len('python')
sum([10,20,30])
print(len('python'))
print(sum([10,20,30]))

delivery_partner="swiggy"

def hotel():
    item="pizza"

    def order_now():
        quantity=2
        print(f"ordering {quantity} {item} using {delivery_partner}")
    order_now()

hotel()

print(delivery_partner)

g="10"
h="1"

print(int(g)+int(h))

j="10.5"

print(type(float(j)))

k="A"
print(type(k))

