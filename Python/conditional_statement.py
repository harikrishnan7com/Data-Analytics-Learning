#if
#if else
#if elif elif else
#nested if else
#if else using and or operator

age=15
if age >= 18:
    print("You are eligible to vote")
else:
    print("you are not eligible to vote")

mark=75

if mark >=90:
    print("Grade A")
elif mark >=70:
    print("Grade B")
elif mark>=50:
    print("Grade C")
else:
    print("fail")

Age=20
has_licsence ='yes'
if Age >=18:
    if has_licsence=='yes':
        print("you can drive")
    else:
        print("go and take license")
else:
    print("you are too young to drive")


Mark=40
attendance = 77

if Mark >=55 and attendance >=70:
    print("Allowed for exam")
else:
    print("not alloweded")



recharge_amount=700
data_balance=1.5

if recharge_amount >=399 or data_balance >=1:
    print("you are eligible for bonus data")
else:
    print("you are not eligible for bonus data")


order_amount=1000
days="monday"
membership='gold'

if(order_amount >=1000 and days in ['saturday','sunday']) or membership=='gold':
    print("20% discount")
else:
    print("no discount")
